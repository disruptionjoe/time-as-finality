# Is Protocol Depth a T584 Invariant? The Closure-Member Merge Test (Un-T-Numbered Exploration Companion)

**Status:** review-only, deliberately un-T-numbered — matching the posture of
the composition-extensivity gate and the Landauer overlay, and respecting
T587's stop on new T-number scaffolds derived from T586 alone. No claim, Canon
Index tier, verdict, CLAIM-LEDGER row, hypothesis, Lane control, priority, or
public posture moves. Nothing is written under `results/`.
**Date:** 2026-07-30
**Model:**
[`models/t584_closure_merge_invariance_probe.py`](../models/t584_closure_merge_invariance_probe.py)
(the driver; both convention arms, admissibility, controls) plus the orbit
extension added to
[`models/capability_graded_finality_probe.py`](../models/capability_graded_finality_probe.py)
(`merge_closure_members`, `price_axis_row`, `partition_price_axes`,
`_closure_merge_leg`, `_closure_merge_counterexample_leg`).
**Addresses:** `VERDICT.md` modal item 3 — *"The extensivity burdens
(canonical contextualization; T584-invariant scalarization) discharged would
make a capability density definable"* — and
[composition-extensivity-execution-2026-07-28.md](composition-extensivity-execution-2026-07-28.md),
which lists "a declared T584-invariant scalarization" among *"open,
unattempted burdens"* and names it as one of two things standing "between this
result and any actual density."
**Construction fork:** BOTH declared un-commit conventions are run and
reported side by side (`CONVENTION_CLOSURE`, `CONVENTION_CLOSURE_FREE`), per
the AGENTS.md construction-fork rule and the RUN-20260729-081543 standing
instruction. Quoting either arm alone would void this note.
**Tags:** `research_note` · `review_only` · `un_t_numbered` ·
`negative_result` · `both_convention_arms`

---

## 0. The one-line result

**Protocol depth `n` is not a usable T584-invariant scalarization for C(R)
under either declared un-commit convention — and it fails for a *different*
reason on each arm.** On `CONVENTION_CLOSURE` it is not invariant: a
closure-member merge that exactly conserves the thermodynamic currency drops
`n` from 4 to 3 and drags every count-indexed axis with it. On
`CONVENTION_CLOSURE_FREE` it is invariant only because it is constant —
`n ≡ 1` across the whole fixture, so it carries no information at all.

A Norton-style `Σ_steps k_B ln Ω_step` — a sum over protocol steps, i.e. a
depth-indexed scalarization — is therefore **excluded** as the declared
scalarization for C(R) on this fixture class.

## 1. The orbit hole this closes

The gap was found by reading `models/capability_graded_finality_probe.py`, not
by reading any note. Its T584 invariance orbit contained exactly four legs:

| leg | what it moves | does it move `n`? |
| --- | --- | :---: |
| `_representation_leg` | units (joule round trip), task-interface aliases, protocol/context labels | no |
| `_gauge_leg` | bit-label gauge swap `p → 1-p` on every carrier | no |
| `_coarse_graining_leg` | recoats declared-irrelevant `display_label` / `sensor_serial` / `coordinate_name` | no |
| `_merge_counterexample_leg` | merges **task** vocabulary via `task_aliases` (must-fail control) | no |

Every one of them acts on the *representation* of a fixed set of individuated
records. Meanwhile `price_un_commit` indexes five of the six
`PerformancePoint` axes by `n = len(members)`:

```text
success            = 0.999 ** n
time_cost          = n * 1.0 + destab_units + floors
communication_cost = 0.05 * n
memory_cost        = 0.1  * n
error              = 0.001 + 0.0005 * n
energy_cost        = destab_units + floors      # the one axis not count-indexed
```

So the model priced finality by a quantity whose invariance had never been
checked. This note supplies the missing morphism and checks it.

## 2. The morphism

`merge_closure_members` merges two members of one un-commit closure into a
single declared record:

- **omega is additive** — the merged record carries `ω_left + ω_right`. This
  is the morphism's declared conservation law, and it is what makes the test
  sharp: the merge is *designed* to leave the thermodynamic currency alone.
- **one declared carrier**, at the two members' common declared distribution.
  The construction **refuses** a pair with unequal declared `p_one` rather
  than inventing a merged distribution (checked control C7).
- **the record order is rewired** by identifying the two producer events;
  the internal edge between them is absorbed, never left as a self-loop.

The concrete instance: `r_known_zero` (ω 4.0) + `r_copied_zero` (ω 6.0) →
`r_seed_copy_merged` (ω 10.0). Baseline closure of `r_known_zero` is
`{r_known_zero, r_copied_zero, r_erased_standard, r_erasure_certificate}`,
n = 4, ω_total = 24.0 nats. After the merge: n = 3, ω_total = 24.0 nats.

## 3. The full margin vector — never a scalar

### 3.1 `CONVENTION_CLOSURE`

| axis | with distribution access | blind (no `memory_record_distribution`) |
| --- | --- | --- |
| `omega_total_nats` | **invariant** 24.0 | **invariant** 24.0 |
| `destabilization_units` | **invariant** 34.624680981 | **invariant** 34.624680981 |
| `floor_units` | **invariant** 0.0 | moved 4.0 → 3.0 |
| `energy_cost` | **invariant** 34.624680981 | moved 38.624680981 → 37.624680981 |
| `n` | moved 4 → 3 | moved 4 → 3 |
| `success` | moved 0.996005996 → 0.997002999 | same |
| `time_cost` | moved 38.624680981 → 37.624680981 | moved 42.624680981 → 40.624680981 |
| `communication_cost` | moved 0.2 → 0.15 | same |
| `memory_cost` | moved 0.4 → 0.3 | same |
| `error` | moved 0.003 → 0.0025 | same |

The access split is not decoration. T585 charges a blind class the **worst-case
1.0 bit per member**, which makes its Landauer floor count-indexed — so for a
blind class even the energy axis, the one axis not written in terms of `n`,
moves under the merge. **The strictly merge-invariant residue across all
fifteen declared classes is `{omega_total_nats, destabilization_units}` — the
two faces of a single number.**

That residue is exactly the quantity
[commit-module-s6-series-conclusion-2026-07-28.md](commit-module-s6-series-conclusion-2026-07-28.md)
§3 classifies as a **genuinely shared import** (the standard thermodynamic
record module — Landauer, Crooks, decoherence — "identical entries in both
columns"). A shared import cannot discriminate between the rival accounts. So
the merge-invariant part of the price vector is precisely the part that was
already known to carry no discriminating power.

### 3.2 `CONVENTION_CLOSURE_FREE`

The partition is identical for both access profiles; the numbers below are the
distribution-access values (the blind profile adds its worst-case 1.0-bit floor
to `energy_cost` and `time_cost` on both sides, which shifts the values without
changing which axes move).

| axis | with distribution access |
| --- | --- |
| `n` | **invariant** — but `n ≡ 1` identically |
| `floor_units`, `success`, `communication_cost`, `memory_cost`, `error` | **invariant** |
| `omega_total_nats` | moved 4.0 → 10.0 |
| `destabilization_units` | moved 5.770780164 → 14.426950409 |
| `energy_cost` | moved 5.770780164 → 14.426950409 |
| `time_cost` | moved 6.770780164 → 15.426950409 |

Per kill condition K3, declared in advance: **this arm's triviality is the
fork's verdict on the proposal, not a pass.** `n` takes the single value 1
across all five finite records (`protocol_depth_values_across_fixture: [1]`),
so its invariance is vacuous — a constant is invariant under everything and
scalarizes nothing. And on this arm the merge moves the very currency it
conserved on the other one, because the merged record absorbs the copy's omega
into itself.

### 3.3 The cross-arm reading

```text
cross_arm_invariant_axes: []
```

**No axis of the un-commit price vector is preserved by the closure-member
merge under both declared conventions and both declared access profiles.** The
arms invert each other: the closure arm conserves the thermodynamic currency
and moves the counts; the closure-free arm conserves the counts and moves the
currency. There is no quantity here that is both merge-stable and
convention-stable.

## 4. Admissibility, resolved (a first-class outcome, not a precondition)

Verdict: **`INADMISSIBLE_UNDER_DECLARED_MACHINERY`** — resolved from in-repo
T583/T584/T585 machinery, without inventing declared-context semantics (so K8
does not fire; the answer is determinate, not underdetermined).

Three independent readings, all pointing the same way:

1. **Metadata individuation.** T585's declared
   `irrelevant_coarse_graining_fields` are
   `("display_label", "sensor_serial", "coordinate_name")`. `physical_payload`
   is **not** among them, so it is declared-*relevant*, and
   `t583.project_irrelevant_metadata` leaves the two merge candidates
   distinguishable: `{'physical_payload': 'seed'}` vs
   `{'physical_payload': 'copy'}`. The merge is therefore not an
   irrelevant-coarse-graining morphism.
2. **T584's own envelope criterion.** `t583.compare_envelopes` returns
   `INCOMPARABLE` (≠ `EQUIVALENT`) across the merge, and the frontier drops
   from 5 points to 4 — record resolution is lost. Under
   `t584.audit_morphism`'s logic that is precisely how an inadmissible
   morphism is *caught*.
3. **Morphism-class coverage.** T584's declared admissible kinds, read off
   T584 itself rather than restated, are `representation`, `gauge`,
   `irrelevant_coarse_graining`. Its one caught kind is
   `inadmissible_task_coarse_graining`. **No declared-admissible class acts on
   record identity at all.** A closure-member merge is the record-level
   instance of exactly the caught class.

### 4.1 But the inadmissibility is cheap — and that is the sharp part

The field that blocks the merge is **price-inert**. Scrambling
`physical_payload` on every carrier to a distinct nonsense value leaves the
**entire** grade table byte-identical across all 90 class × record cells:
`price_un_commit` and `grade_commit` never read carrier metadata at all.

So record individuation and the priced quantity are **disjoint**. The
declaration that protects protocol depth from the merge has no consequence for
any number in the price vector. Depth-indexing is convention-carried in the
strictest available sense: it survives only as a declaration about how records
are individuated, and that declaration is invisible to the pricing machinery.
Any coarse-graining that touches record identity — which is exactly what a
*capability density* would have to do — moves it immediately, with the
partition of §3.

Per K2, declared in advance: depth-indexing is therefore written up as
convention-carried and is **not** promoted to a scalarization candidate.

## 5. What moved at the grade layer, and what did not

Honest scope limit. The merge moves the **margin vector on all fifteen
declared classes**, but **flips no `FINAL` verdict anywhere on the fixture**
(`finality_flipped_anywhere: false`). Every status is preserved:
`A_scale_0048/0064/0128` stay `IN_ENVELOPE`; the rest stay `OUT_OF_ENVELOPE_*`
with the status they had. So the result is a statement about the *price
vector's* invariance structure, not a demonstration that merging changes who
can un-commit what on this fixture.

Two further declared bookkeeping facts, reported because they are themselves
admissibility signals rather than nuisances:

- **`requires_task_family_extension: true`** — the merged record's un-commit
  task is in no declared class's task family. The merge changes the task
  vocabulary. The leg extends each class's task family before grading so that
  this cannot masquerade as a *budget* result.
- **`classes_losing_merged_carrier_access: ["A_no_copy_access_0128"]`** —
  access is lifted faithfully (a class reaches the merged carrier iff it
  reached *both* originals), not blanket-granted. Blanket-granting would have
  silently dissolved that class's declared access restriction.

## 6. Instrument validity (K4)

The leg is paired with its own must-fail control, because the existing
`_merge_counterexample_leg` controls *task*-vocabulary merging and does not
cover record-identity merging. All eight controls pass; exit 0 is gated on
them and **not** on the pre-registered predictions.

| control | result |
| --- | :---: |
| `planted_omega_nonconservation_is_caught_on_both_arms` | PASS |
| `axis_detector_silent_under_admissible_morphism` | PASS |
| `merge_leg_bites` | PASS |
| `admissibility_probe_is_two_sided` | PASS |
| `undeclared_convention_fails_closed` | PASS |
| `closure_arm_reproduces_s3_and_free_arm_casualties_pinned` | PASS |
| `merge_refuses_undeclarable_carrier_distribution` | PASS |
| `payload_price_inertness_is_measured_not_asserted` | PASS |

Two design points matter for validity:

- **The detection path is independent of the path under test.** The planted
  violation (a merge declaring ω 8.0 where additivity requires 10.0) is caught
  by directly summing the declared per-event omega ledger — *not* by calling
  `price_un_commit`. Only the merge *construction* is shared. This is the
  specific failure mode the foliation-overlay reproduction was criticized for,
  and it is guarded explicitly.
- **The detector is silent when it should be.** Under a
  declared-irrelevant metadata recoat — a morphism already known admissible —
  the axis detector reports zero moved axes. A detector that flagged
  everything would prove nothing.

The `closure_arm_reproduces_s3_...` control pins the two S3 checks that
`CONVENTION_CLOSURE_FREE` is already documented to kill
(`anti_scalarization_incomparable_margins`, `order_compatibility_with_t586`,
per RUN-20260729-081543), so a new or vanished casualty surfaces rather than
passing unnoticed.

## 7. Pre-registration outcomes (frozen before execution; outcomes are data)

| id | prediction | verdict |
| --- | --- | :---: |
| P1 | closure arm: ω fixed, `n` 4→3, count-indexed axes move | CONFIRMED |
| P2 | floors/energy invariant only under distribution access | CONFIRMED |
| P3 | closure-free arm: `n ≡ 1`, invariant but informationless | CONFIRMED |
| P4 | merge is inadmissible under the declared machinery | CONFIRMED |
| P5 | the blocking field is price-inert | CONFIRMED |

## 8. What this does NOT establish

Stated as explicitly as the positive findings.

- **No general claim.** The fixture is five declared records plus one declared
  horizon record under two declared conventions. Nothing here is a claim about
  the price of finality in general, about records as such, about spacetime, or
  about any continuum limit. No continuum bridge, no physical-frame reading,
  no first-person reading.
- **No frame evidence, and a clean pass would not have been either.**
  [covariant-formulability-capability-rate-2026-07-28.md](covariant-formulability-capability-rate-2026-07-28.md)
  already exited COVARIANTIZABLE at comparator parity, so even a fully
  invariant capability rate would not be evidence for a preferred frame. This
  is a negative result about one candidate scalarization; it is not a result
  about the global-tick question at all.
- **The VERDICT modal-3 burden is not discharged — it is narrowed.** One
  candidate scalarization is excluded. Canonical contextualization, the other
  named burden, is untouched. No capability density becomes definable here,
  and none is constructed.
- **No claim of an alternative.** Excluding depth does not nominate
  `omega_total`. The surviving residue is a *shared* import (S6 §3) and so
  cannot discriminate; §3.3 shows it is not convention-stable either.
- **No admissibility semantics were invented.** The merge was not made
  admissible in order to get an answer. That would have been a retune, and K8
  bars it.
- **No first-person, observer, or indexical content.** The TaF-3 embargo is
  untouched, and nothing here is usable as a proxy for the broad
  first-person-finality headline. T226's continuum bridge, TaF-2, and F4 are
  not touched.
- **Depth's status at the grade layer.** No `FINAL` verdict moves on this
  fixture (§5); a fixture where the merge crosses a budget threshold was not
  constructed and is not claimed to exist.

## 9. Provenance

- `python3 -B -m models.t584_closure_merge_invariance_probe` — exit 0,
  deterministic (byte-identical across repeat runs), all 8 controls pass, all
  5 pre-registrations CONFIRMED, verdict
  `PROTOCOL_DEPTH_IS_NOT_A_USABLE_T584_INVARIANT_ON_EITHER_ARM`.
- `python3 -B -m models.capability_graded_finality_probe` — exit 0, still
  **16/16** gated checks, kill verdict still `S3_KILL_DOES_NOT_FIRE`, published
  W_rev table unchanged. The orbit extension is reported as payload data under
  `t584_closure_merge_orbit_extension` and is deliberately **not** added to
  S3's gated check tuple: S3's kill verdict and W_rev table are frozen surfaces
  that downstream artifacts re-execute against.
- `python3 -B -m models.uncommit_convention_fork_probe` — exit 0; its
  `closure_branch_reproduces_published_s3` control still passes, confirming the
  S3 edit did not disturb the published table.
- Regression, all exit 0: `t583_capability_contract_v1`,
  `t584_capability_invariance_morphism_gate`,
  `t585_landauer_physical_capability_gate`,
  `t586_record_capability_order_gate`, `type_extension_witness_probe`,
  `nucleation_ratchet_toy`, `composition_extensivity_probe`.
