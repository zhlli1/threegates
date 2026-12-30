"""Gate 2 — robustness of the ranking (contract §3, Gate 2; paper §2.2).

Per pair, reported separately: estimated difference, difference interval,
win shares, bootstrap share, retrospective design-resolvability
(MDE vs delta: design-adequacy diagnostic, never superiority evidence, not a practical-licensing condition),
statistical evidence (interval excludes zero) judged separately from
practical superiority (LCB95 > delta), and the licensed claim level
(paper §2.4). Plus bootstrap rank intervals under a declared tie
convention, adjacent reversal probabilities, and descriptive anchor
groups (paper §7).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from itertools import combinations

import numpy as np
import pandas as pd

from .data import AuditData
from .stats import DEFAULT_N_BOOT, DEFAULT_SEED, mde, percentile_interval
from .licensing import license_pair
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
    statistical_evidence: bool | None = None
    practical_superiority: bool | None = None
    design_adequacy: bool | None = None  # MDE <= delta; diagnostic only
    licensed_level: str = "Observed"
    winner: str | None = None
    fallback: str = ""
    missing_for_next_level: str | None = None
    status: Status = Status.SUPPORTED

    def to_dict(self) -> dict:
        d = {k: getattr(self, k) for k in (
            "a", "b", "n_shared", "mean_diff", "ci_lo", "ci_hi",
            "ci_excludes_zero", "win_share", "tie_share", "loss_share",
            "bootstrap_share_a_gt_b", "sigma_d", "mde", "resolvable",
            "adjacent", "reversal_probability", "statistical_evidence",
            "practical_superiority", "design_adequacy", "licensed_level", "winner",
            "fallback", "missing_for_next_level",
        )}
        d["status"] = str(self.status)
        return d


@dataclass
class RankResult:
    config: str
    point_rank: int
    rank_lo: float
    rank_hi: float
    group: int | None = None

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
            "group": self.group,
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
    tie_handling: str = "stable"
    groups: list[list[str]] = field(default_factory=list)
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
            "tie_handling": self.tie_handling,
            "groups": self.groups,
            "group_status": ("descriptive summaries of observed uncertainty; "
                             "not equivalence classes, not simultaneous "
                             "confidence sets; a boundary does not establish "
                             "that every cross-group pair differs"),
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


TIE_HANDLING = ("stable", "midrank", "random")


def _ranks_for(scores: np.ndarray, appearance_order: np.ndarray,
               tie_handling: str, rng: np.random.Generator) -> np.ndarray:
    """Ranks (1=best) under a tie convention (paper §3.3).

    stable: ordinal ranks, ties broken by headline/appearance order — the
    convention most favorable to the displayed ordering. midrank: ties
    share their average rank. random: ties broken uniformly at random.
    NaN scores rank last (stable/midrank by appearance among NaNs).
    """
    filled = np.where(np.isnan(scores), -np.inf, scores)
    if tie_handling == "midrank":
        return _average_ranks(filled)
    if tie_handling == "random":
        key = filled + rng.random(len(scores)) * 1e-9
        order = np.argsort(-key, kind="stable")
    else:  # stable
        order = np.lexsort((appearance_order, -filled))
    ranks = np.empty(len(scores), dtype=float)
    ranks[order] = np.arange(1, len(scores) + 1)
    return ranks


def anchor_groups(ordering: list[str], ranks: list[RankResult],
                  pairs: list[PairResult]) -> list[list[str]]:
    """Descriptive anchor groups (paper §7): sort by headline score; the
    highest ungrouped config anchors; each subsequent config joins while
    its rank interval overlaps the anchor's AND its paired-difference
    interval against the anchor includes zero. First failure anchors the
    next group. Descriptive only — not equivalence classes."""
    rank_by = {r.config: r for r in ranks}
    pair_by = {frozenset((p.a, p.b)): p for p in pairs}
    groups: list[list[str]] = []
    i = 0
    while i < len(ordering):
        anchor = ordering[i]
        group = [anchor]
        j = i + 1
        while j < len(ordering):
            cfg = ordering[j]
            ra, rc = rank_by[anchor], rank_by[cfg]
            overlaps = rc.rank_lo <= ra.rank_hi and ra.rank_lo <= rc.rank_hi
            pair = pair_by.get(frozenset((anchor, cfg)))
            includes_zero = (pair is not None and pair.ci_lo is not None
                             and pair.ci_lo <= 0 <= pair.ci_hi)
            if overlaps and includes_zero:
                group.append(cfg)
                j += 1
            else:
                break
        groups.append(group)
        i = j
    for gi, group in enumerate(groups, start=1):
        for cfg in group:
            rank_by[cfg].group = gi
    return groups


def audit_gate2(
    data: AuditData,
    *,
    delta: float = 0.05,
    n_boot: int = DEFAULT_N_BOOT,
    seed: int = DEFAULT_SEED,
    tie_handling: str = "stable",
) -> Gate2Result:
    if tie_handling not in TIE_HANDLING:
        raise ValueError(f"tie_handling must be one of {TIE_HANDLING}")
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
    # Stable tie-break follows the headline (point) ordering, so bootstrap
    # ties preserve the displayed order — the paper's convention (§3.3).
    appearance_order = np.array([point_rank[c] for c in configs])
    boot_ranks = np.vstack([
        _ranks_for(boot_means[b], appearance_order, tie_handling, rng)
        for b in range(n_boot)
    ])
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

    for p in pairs:
        lic = license_pair(p, delta=delta)
        p.statistical_evidence = lic.statistical_evidence
        p.practical_superiority = lic.practical_superiority
        p.design_adequacy = lic.design_adequacy
        p.licensed_level = lic.level
        p.winner = lic.winner
        p.fallback = lic.fallback
        p.missing_for_next_level = lic.missing_for_next_level
    groups = anchor_groups(ordering, rank_results, pairs)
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
        f"rank intervals/reversals use tie_handling={tie_handling!r}; "
        "'stable' (ordinal, headline order) is the convention most "
        "favorable to the displayed ordering (paper §3.3); 'midrank' and "
        "'random' are neutral conventions.",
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
        tie_handling=tie_handling,
        groups=groups,
        notes=notes,
    )
