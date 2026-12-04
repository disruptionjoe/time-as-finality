---
artifact_type: run_plan_and_receipt
status: complete
run_id: RUN-20260730-060917-time-as-finality-progress
owner_id: time-as-finality
workflow: repository-work-cycle-nbl
mode: execute
lane_id: '1'
starting_revision: d6e2015
manifest_revision: 1
---

# Is protocol depth a T584 invariant? The closure-member merge test

## Objective

Add a declared closure-member merge morphism to the T584 invariance orbit of
`models/capability_graded_finality_probe.py`, and determine whether protocol
depth `n` — the un-commit closure's cardinality, which indexes five of the six
`PerformancePoint` axes — is a T584 invariant. Run it under BOTH declared
un-commit conventions. Resolve admissibility as a first-class outcome rather
than assuming it.

The blocker is named by the repo independently of any mailbox note.
`VERDICT.md` modal item 3: *"The extensivity burdens (canonical
contextualization; T584-invariant scalarization) discharged would make a
capability density definable."*
`explorations/composition-extensivity-execution-2026-07-28.md` lists "a
declared T584-invariant scalarization" among "open, unattempted burdens."
Protocol depth is the most obvious candidate scalarization and had never been
tested against the orbit.

The gap was verified by reading the code, not the note: `_coarse_graining_leg`
only recoats declared-irrelevant metadata; `_merge_counterexample_leg` merges
task vocabulary via `task_aliases`. No morphism in the orbit moved
`n = len(members)`.

## Preflight

- Checkout clean at `d6e2015`, branch `agent/research-compute-cleanup-2026-07-22`.
- `git rev-parse --git-path capacityos-writer.lock` resolves to a path that
  does not exist. No writer lock; no other writer's lock touched.
- `AGENTS.md` and `CHARTER.md` (reframed 2026-07-27) read first.
- Standing steering honored: T226's continuum bridge, TaF-2, and F4 are not
  touched; the TaF-3 embargo is neither proxied, retuned, nor lifted.
- Mailbox notes treated as proposals with no authority. The object's
  specification is derivable from the code's visible orbit hole alone, and its
  expected outcome excludes the 20260729 note's own proposed Norton-style
  scalarization.

## Declared write boundary

- `models/capability_graded_finality_probe.py` (orbit extension only; the
  gated 16-check tuple, the kill verdict, and the published W_rev table are
  NOT touched)
- `models/t584_closure_merge_invariance_probe.py` (new)
- `explorations/protocol-depth-t584-invariance-2026-07-30.md` (new,
  un-T-numbered)
- `literature/N8-h7-stochastic-thermodynamic-absorbers.md` (one absorber row
  plus three primary sources; non-load-bearing companion)
- this run record

Explicitly out of boundary and not edited: `CHARTER.md`, `LANE-STATE.yaml`,
`LANES.yaml`, `CLAIM-LEDGER.md`, `VERDICT.md`, `HYPOTHESES.md`, anything under
`results/`, `claims/`, or `tests/`. No T-number minted.

## Validation plan

- `python3 -B -m models.t584_closure_merge_invariance_probe` — must exit 0 on
  instrument-validity controls alone; pre-registration outcomes are data and
  must not gate.
- `python3 -B -m models.capability_graded_finality_probe` — must still exit 0
  at 16/16 with `S3_KILL_DOES_NOT_FIRE`.
- `python3 -B -m models.uncommit_convention_fork_probe` — its
  `closure_branch_reproduces_published_s3` control must still pass, proving
  the S3 edit did not disturb the published W_rev table.
- Determinism: run both new/edited modules twice and `cmp` the output.
- Regression sweep over the directly coupled modules.
- `git diff --check`.

## Execution

Added to `models/capability_graded_finality_probe.py`:
`merge_closure_members` (the morphism construction, with additive omega as its
declared conservation law), `price_axis_row` / `partition_price_axes` (the
per-axis partition — never a scalar), `_closure_merge_leg`, and its paired
must-fail control `_closure_merge_counterexample_leg`. Results are exposed as
payload data under `t584_closure_merge_orbit_extension` and deliberately NOT
added to the gated check tuple, because S3's kill verdict and W_rev table are
frozen surfaces that downstream artifacts re-execute against.

Added `models/t584_closure_merge_invariance_probe.py` as the driver: both
convention arms via the fork probe's own rebinding mechanism, admissibility
resolution, the price-inertness measurement, and eight instrument-validity
controls.

Two defects in my own instrument were found and fixed during execution, both
recorded here because they changed the reported result:

1. The first grade comparison reported 15 finality flips. These were a task
   vocabulary artifact — the merged record's un-commit task is in no declared
   class's task family, so every class graded it `OUT_MENU`/FINAL. Fixed by
   extending each class's task family before grading and reporting
   `requires_task_family_extension` separately as the admissibility signal it
   actually is. Corrected result: no finality flips anywhere.
2. Blanket-granting merged-carrier access would have silently dissolved
   `A_no_copy_access_0128`'s declared access restriction. Fixed to lift access
   faithfully — the merged carrier is reachable iff both originals were.

## Result

**Progressed. A decisive negative, pre-registered and confirmed on both arms.**

`PROTOCOL_DEPTH_IS_NOT_A_USABLE_T584_INVARIANT_ON_EITHER_ARM`, and it fails
for a different reason on each:

- **`CONVENTION_CLOSURE`** — not invariant. A merge that exactly conserves the
  thermodynamic currency drops `n` 4 → 3. Invariant: `omega_total_nats`,
  `destabilization_units`, and — only for classes holding distribution access
  — `floor_units` and `energy_cost`. Moved: `n`, `success`, `time_cost`,
  `communication_cost`, `memory_cost`, `error`, plus `floor_units` and
  `energy_cost` for blind classes, which owe T585's worst-case bit per member.
  The strictly invariant residue across all fifteen declared classes is
  `{omega_total_nats, destabilization_units}` — the two faces of one number,
  which S6 §3 already classifies as a genuinely shared, non-discriminating
  import.
- **`CONVENTION_CLOSURE_FREE`** — invariant only because `n ≡ 1` across the
  whole fixture, so it carries no information. Per K3 that triviality is the
  fork's verdict, not a pass. On this arm the merge moves the currency it
  conserved on the other.
- **Cross-arm: `cross_arm_invariant_axes: []`.** No axis survives both
  conventions and both access profiles. The arms invert each other.

**Admissibility resolved:** `INADMISSIBLE_UNDER_DECLARED_MACHINERY`, from
in-repo machinery, without inventing semantics — so K8 does not fire.
`physical_payload` is declared-relevant under T585, the two candidates carry
distinct payloads, `compare_envelopes` returns `INCOMPARABLE`, and no
declared-admissible T584 class acts on record identity at all.

**And the inadmissibility is cheap.** Scrambling `physical_payload` on every
carrier leaves the entire grade table identical across all 90 class × record
cells: the pricing machinery never reads metadata. Record individuation and
the priced quantity are disjoint, so depth-indexing survives only as a
declaration invisible to the price vector.

Kill conditions: **K2 fires** (merge inadmissible → depth-indexing is
convention-carried, not an invariant, and is NOT promoted to a scalarization
candidate). **K3's degenerate-arm clause fires** and is reported as the fork's
verdict rather than a pass. K1's antecedent (admissible) is false so K1 does
not fire as written, but its operative conclusion holds on the closure arm:
Norton-style `Σ_steps k_B ln Ω_step` is excluded as the declared scalarization
for C(R) on this fixture class. K4, K5, K6, K7, K8 do not fire.

Scope, stated as plainly as the finding: the merge moves the margin vector on
all fifteen classes but **flips no `FINAL` verdict anywhere**. The VERDICT
modal-3 burden is **narrowed, not discharged** — one candidate scalarization is
excluded; canonical contextualization is untouched. No frame evidence of any
kind, and per K7 a clean pass would not have produced any either.

No claim, Canon Index tier, verdict, CLAIM-LEDGER row, hypothesis, Lane
control, priority, or public posture moved. No T-number minted. Nothing
written under `results/`.

## Validation

- `python3 -B -m models.t584_closure_merge_invariance_probe` — exit 0. All 8
  instrument-validity controls PASS; all 5 pre-registrations CONFIRMED.
  Deterministic: byte-identical across repeat runs.
- `python3 -B -m models.capability_graded_finality_probe` — exit 0, still
  **16/16**, `S3_KILL_DOES_NOT_FIRE`. Deterministic across repeat runs.
- `python3 -B -m models.uncommit_convention_fork_probe` — exit 0;
  `closure_branch_reproduces_published_s3` PASS, confirming the published
  W_rev table and thresholds are undisturbed.
- Regression sweep, all exit 0: `t583_capability_contract_v1`,
  `t584_capability_invariance_morphism_gate`,
  `t585_landauer_physical_capability_gate`,
  `t586_record_capability_order_gate`, `type_extension_witness_probe`,
  `nucleation_ratchet_toy`, `composition_extensivity_probe`.
- `git diff --check` — clean.

## Receipt

- Completed: `2026-07-30T06:09:17-05:00`.
- Phase result: `progressed` (decisive negative).
- Actual footprint: exactly the declared write boundary — two model files, one
  un-T-numbered exploration, one literature file, this receipt.
- Not committed. Working tree left dirty for review, as instructed.
- Attention route: none. The result narrows the VERDICT modal-3 extensivity
  burden by excluding one candidate scalarization; it does not discharge it,
  and it does not nominate a replacement. Anyone reaching for a depth-indexed
  capability density should read
  `explorations/protocol-depth-t584-invariance-2026-07-30.md` §3.3 and §4.1
  first. Do not quote either convention arm alone.
