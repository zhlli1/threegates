"""Claim licensing (paper §2.4): mechanical demotion across five levels.

Observed -> Statistical -> Practical -> Generalizable -> Decision-relevant.
A claim is licensed at level L only if every necessary condition at L and
below holds.  The interval decides practical licensing
(LCB95 > delta); MDE vs delta is reported separately as a
retrospective design-adequacy diagnostic -- never superiority
evidence and not a necessary condition for the practical claim.  Generalizable requires sensitivity evidence (a
declared estimand whose re-declaration does not reverse the pair, or an
explicit user declaration); Decision-relevant additionally requires the
Gate-3 validity inputs (target estimand, external validation, failure
costs).  Absent inputs stop the claim and name what is missing.
"""
from __future__ import annotations

from dataclasses import dataclass

LEVELS = ["Observed", "Statistical", "Practical", "Generalizable",
          "Decision-relevant"]


@dataclass
class LicensedClaim:
    level: str
    winner: str | None
    loser: str | None
    statistical_evidence: bool | None
    practical_superiority: bool | None
    fallback: str
    missing_for_next_level: str | None
    design_adequacy: bool | None = None  # MDE <= delta; diagnostic only

    def to_dict(self) -> dict:
        return {
            "licensed_level": self.level,
            "winner": self.winner,
            "loser": self.loser,
            "statistical_evidence": self.statistical_evidence,
            "practical_superiority": self.practical_superiority,
            "design_adequacy_mde_le_delta": self.design_adequacy,
            "fallback": self.fallback,
            "missing_for_next_level": self.missing_for_next_level,
        }


def license_pair(pair, *, delta: float,
                 sensitivity_robust: bool | None = None,
                 target_estimand: str | None = None,
                 external_validation: bool | None = None,
                 failure_costs: bool | None = None) -> LicensedClaim:
    """License one PairResult (duck-typed: a, b, mean_diff, ci_lo, ci_hi, mde)."""
    if pair.mean_diff is None or pair.ci_lo is None:
        return LicensedClaim(
            "Observed", None, None, None, None,
            "Inconclusive: too few shared tasks to assess the comparison; "
            "report the recorded scores under the stated protocol only.",
            "enough shared tasks for a paired interval")
    # Orient winner/loser by the observed difference.
    if pair.mean_diff >= 0:
        winner, loser, lo, hi = pair.a, pair.b, pair.ci_lo, pair.ci_hi
    else:
        winner, loser, lo, hi = pair.b, pair.a, -pair.ci_hi, -pair.ci_lo
    statistical = bool(lo > 0)
    practical = bool(lo > delta)  # interval decides; MDE reported separately
    design_adequacy = None if pair.mde is None else bool(pair.mde <= delta)
    if not statistical:
        return LicensedClaim(
            "Observed", winner, loser, False, False,
            f"Inconclusive: {winner} scored above {loser} in this run, but "
            "the paired interval includes zero; report the observed scores "
            "conditional on the stated protocol, not a ranking.",
            "a paired interval excluding zero (Statistical)",
            design_adequacy=design_adequacy)
    if not practical:
        if hi <= delta:
            why = "the interval excludes zero but lies entirely at or below delta"
        else:
            why = "the interval excludes zero but crosses delta (LCB <= delta)"
        return LicensedClaim(
            "Statistical", winner, loser, True, False,
            f"Design-conditional nonzero difference: {winner} exceeds "
            f"{loser}, but practical superiority at delta={delta} is not "
            f"licensed ({why}); report nonzero but practically unresolved.",
            "LCB95(delta-difference) > delta (Practical; MDE vs delta "
            "is a separate design-adequacy diagnostic)",
            design_adequacy=design_adequacy)
    if sensitivity_robust is not True:
        missing = ("sensitivity evidence over the claimed scope: declare the "
                   "strata/estimands covered and show defensible "
                   "re-declarations (mixture/protocol/judge/seed) within "
                   "that coverage do not reverse the pair; outside the "
                   "covered scope Generalizable is not licensed"
                   if sensitivity_robust is None else
                   "sensitivity robustness: a defensible re-declaration "
                   "reverses this pair")
        return LicensedClaim(
            "Practical", winner, loser, True, True,
            f"{winner} beats {loser} by more than delta={delta} under the "
            "stated design/mixture only; a general ranking is not licensed.",
            missing + " (Generalizable)",
            design_adequacy=design_adequacy)
    validity_missing = []
    if not target_estimand:
        validity_missing.append("declared target estimand")
    if external_validation is not True:
        validity_missing.append("external or held-out validation")
    if failure_costs is not True:
        validity_missing.append("failure-cost statement")
    if validity_missing:
        return LicensedClaim(
            "Generalizable", winner, loser, True, True,
            f"{winner} beats {loser} across the sensitivity-covered designs "
            f"only (strata/estimands examined); "
            "restrict the claim to the benchmark outcome — no deployment "
            "claim is licensed.",
            "; ".join(validity_missing) + " (Decision-relevant)",
            design_adequacy=design_adequacy)
    return LicensedClaim(
        "Decision-relevant", winner, loser, True, True,
        f"Adopting {winner} over {loser} for the declared target use is "
        "licensed by the stated validity argument.",
        None)
