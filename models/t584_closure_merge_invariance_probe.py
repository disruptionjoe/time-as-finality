"""Is protocol depth `n` a T584 invariant? The closure-member merge test.

Un-T-numbered exploration companion for
`explorations/protocol-depth-t584-invariance-2026-07-30.md`. Review-only. No
T-number is minted, nothing is written under `results/`, and no claim, canon
tier, verdict, CLAIM-LEDGER row, priority, or posture moves.

THE BLOCKER THIS ADDRESSES. `VERDICT.md` modal item 3 reads: "The extensivity
burdens (canonical contextualization; T584-invariant scalarization) discharged
would make a capability density definable."
`explorations/composition-extensivity-execution-2026-07-28.md` lists "a
declared T584-invariant scalarization" among "open, unattempted burdens." Any
candidate scalarization for C(R) must survive the T584 orbit. Protocol depth
`n` - the un-commit closure's cardinality, i.e. the reverse protocol's step
count - is the most obvious candidate (a Norton-style Sigma_steps k_B ln
O_step is a depth sum) and has never been tested against that orbit.

THE ORBIT HOLE, verified by reading the code and not a note. In
`models/capability_graded_finality_probe.py`, `_representation_leg` changes
units/labels, `_gauge_leg` swaps bit labels, `_coarse_graining_leg` recoats
declared-irrelevant metadata, and `_merge_counterexample_leg` merges TASK
vocabulary through `task_aliases`. Not one of them moves `n = len(members)`.
Meanwhile `price_un_commit` indexes five of the six `PerformancePoint` axes by
n (success = 0.999**n, time, communication, memory, error). The model priced
finality by a quantity whose invariance was never checked.

WHAT THIS MODULE DOES.
  1. Applies the closure-member merge morphism now declared in S3
     (`merge_closure_members` / `_closure_merge_leg`): two members of one
     un-commit closure become one declared record with ADDITIVE omega.
  2. Resolves ADMISSIBILITY as a first-class outcome, not a precondition -
     reported either way, from in-repo T583/T584/T585 machinery only. No new
     declared-context semantics are invented; inventing them to force an
     answer would be a retune.
  3. Reports the FULL per-axis partition of the price vector, never a scalar.
  4. Runs BOTH declared un-commit conventions - CONVENTION_CLOSURE and
     CONVENTION_CLOSURE_FREE - through the fork probe's own rebinding
     mechanism. Reporting one arm alone is forbidden.
  5. Pairs the leg with must-fail controls whose DETECTION path is independent
     of the path under test.

PRE-REGISTRATION IS FROZEN BELOW and its outcomes are data: the predictions do
NOT gate the exit code. Exit 0 iff the instrument-validity controls pass.

Firebreak: FINAL(A, r) remains class-indexed inaccessibility, never
constructor impossibility. Nothing here derives time, temporal order, or
issuance. The fixture is five declared records plus one declared horizon
record under two declared conventions; no statement here is a claim about the
price of finality in general, about records as such, about spacetime, or about
any continuum limit.

Deterministic pure-stdlib: no randomness, no wall-clock, no date values in the
output; byte-identical across repeat runs.

Run: python3 -B -m models.t584_closure_merge_invariance_probe   (from repo root)
"""

from __future__ import annotations

import argparse
import json
from dataclasses import replace
from typing import Any

from models import capability_graded_finality_probe as s3
from models import t583_capability_contract_v1 as t583
from models import t584_capability_invariance_morphism_gate as t584
from models import t585_landauer_physical_capability_gate as t585
from models import t586_record_capability_order_gate as t586
from models import uncommit_convention_fork_probe as fork


ARTIFACT = "t584-closure-merge-invariance-probe-v0.1"
STATUS = "UN_T_NUMBERED_EXPLORATION_COMPANION_REVIEW_ONLY"

PRE_REGISTRATION = {
    "frozen_before_execution": True,
    "P1": (
        "CONVENTION_CLOSURE: the merge holds omega_total and "
        "destabilization_units fixed while n drops 4 -> 3, so protocol depth "
        "is NOT invariant under a morphism that conserves the thermodynamic "
        "currency. Every count-indexed axis moves with it."
    ),
    "P2": (
        "floor_units and energy_cost are merge-invariant ONLY for classes "
        "holding memory_record_distribution access. A blind class owes T585's "
        "worst-case 1.0 bit PER MEMBER, which makes its floor count-indexed, "
        "so the floor and the energy axis move for it too."
    ),
    "P3": (
        "CONVENTION_CLOSURE_FREE: n == 1 identically, so depth is trivially "
        "invariant AND carries zero information across the fixture. Per K3 "
        "that triviality is the fork's verdict on the proposal, not a pass."
    ),
    "P4": (
        "ADMISSIBILITY: the declared-context machinery does NOT admit the "
        "merge. physical_payload is not in T585's declared "
        "irrelevant_coarse_graining_fields, and the two merge candidates "
        "carry distinct payloads ('seed' vs 'copy'), so the merge is not an "
        "irrelevant-coarse-graining morphism; it lands in the same class as "
        "T584's own caught task-vocabulary counterexample."
    ),
    "P5": (
        "The field that blocks the merge is PRICE-INERT: price_un_commit and "
        "grade_commit never read carrier metadata at all. So the "
        "inadmissibility verdict is carried by a declaration that has no "
        "consequence for any number in the price vector."
    ),
}


# ---------------------------------------------------------------------------
# Fixture handles
# ---------------------------------------------------------------------------


def _fixture() -> tuple[frozenset[tuple[str, str]], tuple[s3.RecordCarrier, ...]]:
    closure = frozenset(
        tuple(pair) for pair in t586.run_t586_analysis().order_report.closure
    )
    return closure, s3._declared_carriers()


# ---------------------------------------------------------------------------
# Admissibility, resolved from in-repo machinery (first-class outcome)
# ---------------------------------------------------------------------------


def resolve_admissibility(closure: frozenset[tuple[str, str]],
                          carriers: tuple[s3.RecordCarrier, ...]) -> dict[str, Any]:
    """Does the declared-context machinery admit merging two individuated
    records? Answered from T583/T584/T585 as they stand. Reported either way.
    """
    context = t585._base_context()
    by_record = {c.record_id: c for c in carriers}
    left = by_record[s3.MERGE_LEFT_RECORD]
    right = by_record[s3.MERGE_RIGHT_RECORD]

    # A1. Metadata individuation under the DECLARED irrelevant-field list.
    left_projection = t583.project_irrelevant_metadata(left.metadata, context)
    right_projection = t583.project_irrelevant_metadata(right.metadata, context)
    members_distinguishable = left_projection != right_projection

    # A1-validity, two-sided. The projection probe must call a pair that
    # differs ONLY in declared-irrelevant fields EQUAL, or it is a probe that
    # merely always reports difference.
    recoated = dict(left.metadata)
    recoated.update({"display_label": "recoated", "sensor_serial": "S-Z",
                     "coordinate_name": "y_shifted"})
    probe_ignores_irrelevant = (
        t583.project_irrelevant_metadata(recoated, context) == left_projection
    )
    # Independent read of the same declaration, not routed through the
    # projection function.
    payload_declared_relevant = (
        "physical_payload" not in context.irrelevant_coarse_graining_fields
    )

    # A2. T584's own admissibility criterion: does the morphism preserve the
    # native envelope? `audit_morphism` calls an inadmissible morphism CAUGHT
    # iff the relation is not EQUIVALENT.
    agent = next(a for a in s3._declared_class_grid()
                 if a.class_id == "A_scale_0128")
    merged_carriers, merged_closure, merged_id = s3.merge_closure_members(
        carriers, closure, s3.MERGE_LEFT_RECORD, s3.MERGE_RIGHT_RECORD,
    )
    before_points = tuple(
        s3.price_un_commit(c.record_id, closure, carriers, True).point
        for c in carriers
    )
    after_points = tuple(
        s3.price_un_commit(c.record_id, merged_closure, merged_carriers, True).point
        for c in merged_carriers
    )
    before_env = t583.attainable_envelope(
        context=replace(agent.context, context_id="ctx_premerge"),
        state_id="premerge", candidates=before_points,
    )
    after_env = t583.attainable_envelope(
        context=replace(
            agent.context, context_id="ctx_postmerge",
            task_family=agent.context.task_family
            + (f"{s3.UN_COMMIT_TASK_PREFIX}::{merged_id}",),
        ),
        state_id="postmerge", candidates=after_points,
    )
    relation = t583.compare_envelopes(before_env, after_env)
    envelope_changed = relation != "EQUIVALENT"
    resolution_lost = len(after_env.points) < len(before_env.points)

    # A3. Does ANY declared-admissible T584 morphism class act on record
    # identity? Read the declared kinds off T584 itself rather than restating.
    t584_result = t584.run_t584_analysis()
    admissible_kinds = sorted({
        audit.kind for audit in t584_result.audits if audit.admissible
    })
    caught_kinds = sorted({
        audit.kind for audit in t584_result.audits if not audit.admissible
    })
    record_identity_class_declared = False  # none of the above quotients objects

    inadmissible = (
        members_distinguishable and envelope_changed
        and not record_identity_class_declared
    )
    return {
        "question": (
            "Does the declared-context machinery admit merging two "
            "individuated records of one un-commit closure?"
        ),
        "A1_metadata_individuation": {
            "declared_irrelevant_fields": list(
                context.irrelevant_coarse_graining_fields),
            "left_projection": left_projection,
            "right_projection": right_projection,
            "members_distinguishable_after_projection": members_distinguishable,
            "physical_payload_is_declared_relevant": payload_declared_relevant,
            "probe_ignores_declared_irrelevant_fields": probe_ignores_irrelevant,
        },
        "A2_envelope_criterion": {
            "relation": relation,
            "envelope_changed": envelope_changed,
            "envelope_points_before": len(before_env.points),
            "envelope_points_after": len(after_env.points),
            "record_resolution_lost": resolution_lost,
        },
        "A3_declared_morphism_classes": {
            "t584_admissible_kinds": admissible_kinds,
            "t584_caught_kinds": caught_kinds,
            "any_admissible_class_acts_on_record_identity":
                record_identity_class_declared,
            "note": (
                "Every declared-admissible class acts on the REPRESENTATION of "
                "a fixed set of individuated objects. The one class T584 "
                "catches - inadmissible_task_coarse_graining - is the "
                "object-identity quotient. A closure-member merge is the "
                "record-level instance of exactly the caught class."
            ),
        },
        "verdict": ("INADMISSIBLE_UNDER_DECLARED_MACHINERY" if inadmissible
                    else "ADMISSIBLE_UNDER_DECLARED_MACHINERY"),
        "resolved_without_inventing_semantics": True,
    }


def metadata_is_price_inert(closure: frozenset[tuple[str, str]],
                            carriers: tuple[s3.RecordCarrier, ...]) -> dict[str, Any]:
    """The mechanism behind the admissibility verdict's cheapness.

    `physical_payload` is the field that blocks the merge. Scramble it on every
    carrier to a distinct nonsense value and re-derive the ENTIRE grade table.
    If the table is unchanged, the individuation that protects protocol depth
    is causally disconnected from every number in the price vector.
    """
    agents = s3._declared_class_grid()
    record_ids = tuple(c.record_id for c in carriers) + (s3.HORIZON_RECORD,)
    baseline = s3.grade_table(agents, closure, carriers, record_ids)
    scrambled_carriers = tuple(
        replace(c, metadata={**c.metadata,
                             "physical_payload": f"scrambled_payload_{i:02d}"})
        for i, c in enumerate(carriers)
    )
    scrambled = s3.grade_table(agents, closure, scrambled_carriers, record_ids)
    identical = all(
        baseline[a.class_id][r] == scrambled[a.class_id][r]
        for a in agents for r in record_ids
    )
    payloads_actually_changed = any(
        a.metadata["physical_payload"] != b.metadata["physical_payload"]
        for a, b in zip(carriers, scrambled_carriers)
    )
    return {
        "grade_table_identical_under_payload_scramble": identical,
        "payloads_actually_changed": payloads_actually_changed,
        "cells_compared": len(agents) * len(record_ids),
        "reading": (
            "The declared-relevant field that makes the merge inadmissible is "
            "never read by price_un_commit or grade_commit. Record "
            "individuation and the priced quantity are disjoint."
            if identical and payloads_actually_changed else
            "Payload is NOT price-inert; the mechanism reading does not hold."
        ),
    }


# ---------------------------------------------------------------------------
# The two convention arms
# ---------------------------------------------------------------------------


def arm(convention: str) -> dict[str, Any]:
    """Run the merge leg and read protocol depth under one declared convention."""
    closure, carriers = _fixture()
    with fork._s3_convention(convention):
        payload = s3.run_analysis()
        extension = payload["t584_closure_merge_orbit_extension"]
        depth_values = sorted({
            len(row["closure_records"])
            for record_id, row in payload["un_commit_prices"].items()
            if record_id != s3.HORIZON_RECORD
        })
        merged_carriers, merged_closure, merged_id = s3.merge_closure_members(
            carriers, closure, s3.MERGE_LEFT_RECORD, s3.MERGE_RIGHT_RECORD,
        )
        aggregate_before = sum(c.omega_stab_nats for c in carriers)
        aggregate_after = sum(c.omega_stab_nats for c in merged_carriers)
    legs = extension["leg"]["by_distribution_access"]
    invariant_both_access = sorted(
        set(legs["True"]["invariant_axes"]) & set(legs["False"]["invariant_axes"])
    )
    return {
        "convention": convention,
        "partition_by_distribution_access": legs,
        "invariant_under_both_access_profiles": invariant_both_access,
        "protocol_depth_invariant": legs["True"]["protocol_depth_invariant"],
        "protocol_depth_values_across_fixture": depth_values,
        "protocol_depth_is_degenerate": len(depth_values) <= 1,
        "aggregate_omega_before": round(aggregate_before, s3.ROUND),
        "aggregate_omega_after": round(aggregate_after, s3.ROUND),
        "aggregate_record_count_before": len(carriers),
        "aggregate_record_count_after": len(merged_carriers),
        "grade_deltas": extension["leg"]["grade_deltas"],
        "grade_delta_count": len(extension["leg"]["grade_deltas"]),
        "finality_flipped_anywhere": extension["leg"]["finality_flipped_anywhere"],
        "requires_task_family_extension":
            extension["leg"]["requires_task_family_extension"],
        "classes_losing_merged_carrier_access":
            extension["leg"]["classes_losing_merged_carrier_access"],
        "paired_must_fail_control": extension["paired_must_fail_control"],
        "s3_checks_all_pass": all(c["passed"] for c in payload["checks"]),
        "s3_checks_failed": sorted(
            c["check_id"] for c in payload["checks"] if not c["passed"]),
        "s3_kill_verdict": payload["kill_verdict"],
    }


# ---------------------------------------------------------------------------
# Instrument-validity controls (K4). These, and only these, gate the exit code.
# ---------------------------------------------------------------------------


def _controls(closure: frozenset[tuple[str, str]],
              carriers: tuple[s3.RecordCarrier, ...],
              closure_arm: dict[str, Any],
              free_arm: dict[str, Any],
              admissibility: dict[str, Any],
              inertness: dict[str, Any]) -> list[dict[str, Any]]:
    # C1. The paired must-fail control must catch its planted violation, on
    # BOTH arms, with a detection path independent of price_un_commit.
    c1 = (closure_arm["paired_must_fail_control"]["passed"]
          and free_arm["paired_must_fail_control"]["passed"])

    # C2. The axis detector must report NOTHING moved under a morphism already
    # known to be admissible (declared-irrelevant metadata recoat). A detector
    # that flags everything is not a detector.
    recoated_carriers = tuple(
        replace(c, metadata={**c.metadata, "display_label": "recoated",
                             "sensor_serial": "S-Z",
                             "coordinate_name": "y_shifted"})
        for c in carriers
    )
    before = s3.price_un_commit(s3.MERGE_LEFT_RECORD, closure, carriers, True)
    recoated = s3.price_un_commit(s3.MERGE_LEFT_RECORD, closure,
                                  recoated_carriers, True)
    null_partition = s3.partition_price_axes(
        s3.price_axis_row(before), s3.price_axis_row(recoated))
    c2 = not null_partition["moved_axes"]

    # C3. The leg must actually bite: the honest merge must move something.
    c3 = bool(
        closure_arm["partition_by_distribution_access"]["True"]["moved_axes"])

    # C4. The admissibility probe must be two-sided: it ignores declared
    # -irrelevant differences and still separates the merge candidates.
    a1 = admissibility["A1_metadata_individuation"]
    c4 = (a1["probe_ignores_declared_irrelevant_fields"]
          and a1["members_distinguishable_after_projection"])

    # C5. An undeclared convention name must raise, never silently default.
    try:
        fork._price_for("no_such_convention")
        c5 = False
    except ValueError:
        c5 = True

    # C6. The closure arm must reproduce S3's own gate, or we are not running
    # S3. The closure-free arm must NOT be required to pass: RUN-20260729-081543
    # already established that it kills exactly two S3 checks. That documented
    # casualty set is PINNED here, so a new or missing casualty would surface as
    # an instrument problem rather than pass unnoticed.
    documented_closure_free_casualties = [
        "anti_scalarization_incomparable_margins",
        "order_compatibility_with_t586",
    ]
    c6 = (closure_arm["s3_checks_all_pass"]
          and closure_arm["s3_kill_verdict"] == "S3_KILL_DOES_NOT_FIRE"
          and free_arm["s3_checks_failed"] == documented_closure_free_casualties)

    # C7. The merge construction must refuse an undeclarable merge rather than
    # invent a merged carrier distribution.
    try:
        s3.merge_closure_members(carriers, closure, s3.MERGE_LEFT_RECORD,
                                 "r_biased_reference")
        c7 = False
    except ValueError:
        c7 = True

    return [
        {"control": "planted_omega_nonconservation_is_caught_on_both_arms",
         "passed": c1,
         "note": "K4: if the paired control's planted violation is not caught, "
                 "the leg is not a valid instrument and the run reports no "
                 "verdict on depth. Detection is by direct ledger summation, "
                 "not by the price function under test."},
        {"control": "axis_detector_silent_under_admissible_morphism",
         "passed": c2,
         "note": "A declared-irrelevant metadata recoat must move no axis. "
                 "Guards against a detector that reports movement for "
                 "everything.",
         "observed_moved_axes": sorted(null_partition["moved_axes"])},
        {"control": "merge_leg_bites",
         "passed": c3,
         "note": "The honest merge must move at least one axis, or the test "
                 "is vacuous."},
        {"control": "admissibility_probe_is_two_sided",
         "passed": c4,
         "note": "The projection probe must call declared-irrelevant "
                 "differences equal AND still separate the merge candidates."},
        {"control": "undeclared_convention_fails_closed",
         "passed": c5,
         "note": "An undeclared un-commit convention must raise."},
        {"control": "closure_arm_reproduces_s3_and_free_arm_casualties_pinned",
         "passed": c6,
         "note": "S3's 16 checks and kill verdict must hold on the closure "
                 "arm, or the harness is not running S3. The closure-free arm "
                 "is expected to kill exactly the two checks "
                 "RUN-20260729-081543 documented; that set is pinned so a "
                 "change surfaces instead of passing unnoticed.",
         "observed_closure_free_casualties": free_arm["s3_checks_failed"]},
        {"control": "merge_refuses_undeclarable_carrier_distribution",
         "passed": c7,
         "note": "Merging members with unequal declared p_one would require "
                 "inventing a merged distribution; the construction must "
                 "refuse rather than silently average."},
        {"control": "payload_price_inertness_is_measured_not_asserted",
         "passed": inertness["payloads_actually_changed"],
         "note": "The inertness reading is only meaningful if the scramble "
                 "actually changed the payloads."},
    ]


# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------


def run_analysis() -> dict[str, Any]:
    closure, carriers = _fixture()
    closure_arm = arm(fork.CONVENTION_CLOSURE)
    free_arm = arm(fork.CONVENTION_CLOSURE_FREE)
    admissibility = resolve_admissibility(closure, carriers)
    inertness = metadata_is_price_inert(closure, carriers)
    controls = _controls(closure, carriers, closure_arm, free_arm,
                         admissibility, inertness)
    instrument_valid = all(c["passed"] for c in controls)

    invariant_across_both_arms = sorted(
        set(closure_arm["invariant_under_both_access_profiles"])
        & set(free_arm["invariant_under_both_access_profiles"])
    )

    outcomes = [
        {"id": "P1", "prediction": PRE_REGISTRATION["P1"],
         "observed": closure_arm["partition_by_distribution_access"]["True"],
         "verdict": ("CONFIRMED"
                     if (not closure_arm["partition_by_distribution_access"]
                         ["True"]["protocol_depth_invariant"]
                         and "omega_total_nats" in closure_arm[
                             "partition_by_distribution_access"]["True"][
                                 "invariant_axes"])
                     else "REFUTED")},
        {"id": "P2", "prediction": PRE_REGISTRATION["P2"],
         "observed": {
             "invariant_with_distribution_access":
                 closure_arm["partition_by_distribution_access"]["True"][
                     "invariant_axes"],
             "invariant_without_distribution_access":
                 closure_arm["partition_by_distribution_access"]["False"][
                     "invariant_axes"],
         },
         "verdict": ("CONFIRMED"
                     if (set(closure_arm["partition_by_distribution_access"]
                             ["True"]["invariant_axes"])
                         > set(closure_arm["partition_by_distribution_access"]
                               ["False"]["invariant_axes"]))
                     else "REFUTED")},
        {"id": "P3", "prediction": PRE_REGISTRATION["P3"],
         "observed": {
             "protocol_depth_values": free_arm[
                 "protocol_depth_values_across_fixture"],
             "degenerate": free_arm["protocol_depth_is_degenerate"],
             "invariant": free_arm["protocol_depth_invariant"],
         },
         "verdict": ("CONFIRMED"
                     if (free_arm["protocol_depth_invariant"]
                         and free_arm["protocol_depth_is_degenerate"])
                     else "REFUTED")},
        {"id": "P4", "prediction": PRE_REGISTRATION["P4"],
         "observed": {"verdict": admissibility["verdict"],
                      "relation": admissibility["A2_envelope_criterion"][
                          "relation"]},
         "verdict": ("CONFIRMED"
                     if admissibility["verdict"]
                     == "INADMISSIBLE_UNDER_DECLARED_MACHINERY"
                     else "REFUTED")},
        {"id": "P5", "prediction": PRE_REGISTRATION["P5"],
         "observed": inertness,
         "verdict": ("CONFIRMED"
                     if inertness["grade_table_identical_under_payload_scramble"]
                     else "REFUTED")},
    ]

    depth_usable = (
        closure_arm["protocol_depth_invariant"]
        and not closure_arm["protocol_depth_is_degenerate"]
        and free_arm["protocol_depth_invariant"]
        and not free_arm["protocol_depth_is_degenerate"]
    )

    if not instrument_valid:
        verdict = "INSTRUMENT_INVALID_NO_VERDICT_ON_DEPTH"
    elif depth_usable:
        verdict = "PROTOCOL_DEPTH_SURVIVES_THE_MERGE_ON_BOTH_ARMS"
    else:
        verdict = "PROTOCOL_DEPTH_IS_NOT_A_USABLE_T584_INVARIANT_ON_EITHER_ARM"

    return {
        "artifact": ARTIFACT,
        "status": STATUS,
        "question": (
            "Is protocol depth n - the un-commit closure's cardinality, which "
            "indexes five of the six PerformancePoint axes - invariant under a "
            "declared morphism that merges two members of one un-commit "
            "closure while conserving omega? Answered under BOTH declared "
            "un-commit conventions."
        ),
        "pre_registration": PRE_REGISTRATION,
        "construction_fork_declared": {
            "rule": "AGENTS.md construction-fork rule: name the construction; "
                    "never default silently; a no-go is only as strong as the "
                    "construction it was derived in.",
            "arms": [fork.CONVENTION_CLOSURE, fork.CONVENTION_CLOSURE_FREE],
            "mechanism": "models/uncommit_convention_fork_probe.py rebinds "
                         "s3.price_un_commit for the duration of each arm; S3 "
                         "itself is re-executed verbatim.",
        },
        "admissibility": admissibility,
        "payload_price_inertness": inertness,
        "arms": {
            fork.CONVENTION_CLOSURE: closure_arm,
            fork.CONVENTION_CLOSURE_FREE: free_arm,
        },
        "cross_arm_invariant_axes": invariant_across_both_arms,
        "cross_arm_reading": (
            "No axis of the un-commit price vector is preserved by the "
            "closure-member merge under both declared conventions and both "
            "declared access profiles. On the closure arm the merge conserves "
            "the thermodynamic currency and moves the counts; on the "
            "closure-free arm it conserves the counts and moves the currency. "
            "The two arms invert each other."
            if not invariant_across_both_arms else
            "Some axis survives on both arms; see cross_arm_invariant_axes."
        ),
        "pre_registration_outcomes": outcomes,
        "controls": controls,
        "instrument_valid": instrument_valid,
        "verdict": verdict,
        "what_this_does_not_establish": [
            "No general claim about the price of finality, about records as "
            "such, about spacetime, or about any continuum limit. The fixture "
            "is five declared records plus one declared horizon record under "
            "two declared conventions.",
            "No frame evidence of any kind. "
            "explorations/covariant-formulability-capability-rate-2026-07-28.md "
            "already exited COVARIANTIZABLE at comparator parity, so even a "
            "fully invariant capability rate would not be evidence for a "
            "preferred frame.",
            "No discharge of the VERDICT modal-3 extensivity burden. This "
            "narrows the burden by excluding one candidate scalarization; it "
            "does not discharge it, and canonical contextualization is "
            "untouched.",
            "No first-person, observer, or indexical content; the TaF-3 "
            "embargo is untouched and nothing here is usable as a proxy for "
            "the broad first-person-finality headline.",
            "No claim, canon tier, verdict, CLAIM-LEDGER row, hypothesis, "
            "Lane control, priority, or public posture moves; no T-number is "
            "minted; nothing is written under results/.",
        ],
        "firebreak": s3.FIREBREAK_STATEMENT,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args(argv)
    payload = run_analysis()
    print(json.dumps(payload, indent=2, sort_keys=True, default=str))
    return 0 if payload["instrument_valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
