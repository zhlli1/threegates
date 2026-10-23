"""Gate 2 — robustness of the ranking (contract §3, Gate 2).

Five quantities per pair, defined and reported separately: estimated
difference, difference interval, win shares, bootstrap share, and
design-resolvability (MDE <= delta). Plus bootstrap rank intervals and
adjacent-pair reversal probabilities.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from itertools import combinations

import numpy as np
import pandas as pd

from .data import AuditData
from .stats import DEFAULT_N_BOOT, DEFAULT_SEED, mde, percentile_interval
from .status import Note, Status

MIN_SHARED_TASKS = 10  # [tool rule] contract §3, Gate 2


@dataclass
class PairResult:
    a: str
    b: str
    n_shared: int
    mean_diff: float | None
    ci_lo: float | None
    ci_hi: float | None
    ci_excludes_zero: bool | None
    win_share: float | None  # share of shared tasks where a > b
    tie_share: float | None
    loss_share: float | None
    bootstrap_share_a_gt_b: float | None  # bootstrap share, NOT a posterior
    sigma_d: float | None
    mde: float | None
    resolvable: bool | None
    adjacent: bool = False
    reversal_probability: float | None = None
    status: Status = Status.SUPPORTED

    def to_dict(self) -> dict:
        d = {k: getattr(self, k) for k in (
            "a", "b", "n_shared", "mean_diff", "ci_lo", "ci_hi",
            "ci_excludes_zero", "win_share", "tie_share", "loss_share",
            "bootstrap_share_a_gt_b", "sigma_d", "mde", "resolvable",
            "adjacent", "reversal_probability",
        )}
        d["status"] = str(self.status)
        return d


@dataclass
class RankResult:
    config: str
    point_rank: int
    rank_lo: float
    rank_hi: float

    @property
    def rank_width(self) -> float:
        return self.rank_hi - self.rank_lo

    def to_dict(self) -> dict:
        return {
            "config": self.config,
            "point_rank": self.point_rank,
            "rank_lo": self.rank_lo,
            "rank_hi": self.rank_hi,
            "rank_width": self.rank_width,
        }


@dataclass
class Gate2Result:
    delta: float
    pairs: list[PairResult]
    ranks: list[RankResult]
    ordering: list[str]
    n_adjacent: int
    n_adjacent_resolvable: int
    n_pairs_resolvable: int
    median_mde: float
    median_rank_width: float
    median_reversal_probability: float
    status: Status
    notes: list[Note] = field(default_factory=list)

    def pairs_frame(self) -> pd.DataFrame:
        return pd.DataFrame([p.to_dict() for p in self.pairs])

    def adjacent_pairs(self) -> list[PairResult]:
        return [p for p in self.pairs if p.adjacent]

    def to_dict(self) -> dict:
        return {
            "status": str(self.status),
            "delta": self.delta,
            "n_adjacent": self.n_adjacent,
            "n_adjacent_resolvable": self.n_adjacent_resolvable,
            "n_pairs": len(self.pairs),
            "n_pairs_resolvable": self.n_pairs_resolvable,
            "median_mde": self.median_mde,
            "median_rank_width": self.median_rank_width,
            "median_reversal_probability": self.median_reversal_probability,
            "ranks": [r.to_dict() for r in self.ranks],
            "adjacent_pairs": [p.to_dict() for p in self.adjacent_pairs()],
            "notes": [n.to_dict() for n in self.notes],
        }


def _average_ranks(scores: np.ndarray) -> np.ndarray:
    """Ranks (1 = best) with ties assigned their average rank."""
    order = np.argsort(-scores, kind="stable")
    ranks = np.empty(len(scores), dtype=float)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and scores[order[j + 1]] == scores[order[i]]:
            j += 1
        ranks[order[i : j + 1]] = (i + j) / 2 + 1
        i = j + 1
    return ranks


def audit_gate2(
    data: AuditData,
    *,
    delta: float = 0.05,
    n_boot: int = DEFAULT_N_BOOT,
    seed: int = DEFAULT_SEED,
) -> Gate2Result:
    rng = np.random.default_rng(seed)
    matrix = data.task_score_matrix()
    configs = data.configs
    tasks = data.tasks
    values = matrix.to_numpy(dtype=float)  # C x T, NaN where not attempted
    point_scores = np.nanmean(values, axis=1)

    # Point ordering (contract §3 ordering rule): descending score; exact
    # ties broken by first appearance in the input, which preserves a
    # published leaderboard's order within ties.
    appearance = data.order_index
    order_idx = sorted(
        range(len(configs)),
        key=lambda i: (-point_scores[i], appearance[configs[i]]),
    )
    ordering = [configs[i] for i in order_idx]
    point_rank = {configs[i]: r + 1 for r, i in enumerate(order_idx)}
    adjacent_set = {
        frozenset((ordering[k], ordering[k + 1])) for k in range(len(ordering) - 1)
    }

    # Joint bootstrap over the union task set for rank distributions:
    # tasks resampled with replacement, each configuration scored on the
    # resampled tasks it attempted.
    boot_means = np.full((n_boot, len(configs)), np.nan)
    task_idx = rng.integers(0, len(tasks), size=(n_boot, len(tasks)))
    for b in range(n_boot):
        sampled = values[:, task_idx[b]]
        with np.errstate(invalid="ignore"):
            boot_means[b] = np.nanmean(sampled, axis=1)
    boot_ranks = np.apply_along_axis(_average_ranks, 1, boot_means)
    rank_results: list[RankResult] = []
    for i, cfg in enumerate(configs):
        lo, hi = percentile_interval(boot_ranks[:, i])
        rank_results.append(
            RankResult(config=cfg, point_rank=point_rank[cfg], rank_lo=lo, rank_hi=hi)
        )
    rank_results.sort(key=lambda r: r.point_rank)

    # Reversal probability for adjacent pairs, from the joint bootstrap:
    # share of resamples where the lower-ranked configuration ranks above.
    reversal: dict[frozenset, float] = {}
    col = {cfg: i for i, cfg in enumerate(configs)}
    for k in range(len(ordering) - 1):
        a, b = ordering[k], ordering[k + 1]
        ra, rb = boot_ranks[:, col[a]], boot_ranks[:, col[b]]
        reversal[frozenset((a, b))] = float(np.mean(rb < ra))

    # Pairwise quantities on shared tasks.
    pairs: list[PairResult] = []
    n_not_assessable = 0
    for ia, ib in combinations(range(len(configs)), 2):
        a, b = configs[ia], configs[ib]
        va, vb = values[ia], values[ib]
        shared = ~np.isnan(va) & ~np.isnan(vb)
        n_shared = int(shared.sum())
        is_adjacent = frozenset((a, b)) in adjacent_set
        if n_shared < MIN_SHARED_TASKS:
            n_not_assessable += 1
            pairs.append(PairResult(
                a=a, b=b, n_shared=n_shared, mean_diff=None, ci_lo=None,
                ci_hi=None, ci_excludes_zero=None, win_share=None,
                tie_share=None, loss_share=None, bootstrap_share_a_gt_b=None,
                sigma_d=None, mde=None, resolvable=None, adjacent=is_adjacent,
                reversal_probability=reversal.get(frozenset((a, b))),
                status=Status.NOT_ASSESSABLE,
            ))
            continue
        diffs = va[shared] - vb[shared]
        idx = rng.integers(0, n_shared, size=(n_boot, n_shared))
        boot_diffs = diffs[idx].mean(axis=1)
        lo, hi = percentile_interval(boot_diffs)
        sd = float(np.std(diffs, ddof=1)) if n_shared > 1 else 0.0
        pair_mde = mde(sd, n_shared)
        pairs.append(PairResult(
            a=a, b=b, n_shared=n_shared,
            mean_diff=float(diffs.mean()),
            ci_lo=lo, ci_hi=hi,
            ci_excludes_zero=bool(lo > 0 or hi < 0),
            win_share=float(np.mean(diffs > 0)),
            tie_share=float(np.mean(diffs == 0)),
            loss_share=float(np.mean(diffs < 0)),
            bootstrap_share_a_gt_b=float(np.mean(boot_diffs > 0)),
            sigma_d=sd,
            mde=float(pair_mde),
            resolvable=bool(pair_mde <= delta),
            adjacent=is_adjacent,
            reversal_probability=reversal.get(frozenset((a, b))),
            status=Status.SUPPORTED,
        ))

    adjacent = [p for p in pairs if p.adjacent]
    assessable_adjacent = [p for p in adjacent if p.status == Status.SUPPORTED]
    # The headline MDE summary is over adjacent pairs (the paper's usage);
    # per-pair MDEs for all pairs remain in the pairs table.
    mdes = [p.mde for p in assessable_adjacent if p.mde is not None]
    revs = [p.reversal_probability for p in adjacent if p.reversal_probability is not None]
    notes: list[Note] = []
    if n_not_assessable:
        notes.append(Note(
            "warning",
            f"{n_not_assessable} pair(s) share fewer than {MIN_SHARED_TASKS} "
            "tasks and are Not Assessable (contract §3, Gate 2 tool rule)",
        ))
    notes.append(Note(
        "info",
        "pairwise results are descriptive reporting with uncertainty; no "
        "multiplicity control is applied (contract §3, Gate 2 stance). "
        "Multiplicity adjustment would widen every interval and cannot "
        "create separations the unadjusted intervals lack.",
    ))
    status = Status.QUALIFIED if n_not_assessable else Status.SUPPORTED
    return Gate2Result(
        delta=delta,
        pairs=pairs,
        ranks=rank_results,
        ordering=ordering,
        n_adjacent=len(adjacent),
        n_adjacent_resolvable=int(sum(1 for p in assessable_adjacent if p.resolvable)),
        n_pairs_resolvable=int(sum(1 for p in pairs if p.resolvable)),
        median_mde=float(np.median(mdes)) if mdes else float("nan"),
        median_rank_width=float(np.median([r.rank_width for r in rank_results])),
        median_reversal_probability=float(np.median(revs)) if revs else float("nan"),
        status=status,
        notes=notes,
    )
