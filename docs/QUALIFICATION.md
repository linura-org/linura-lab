# Qualification and release discipline

**Status:** target gates. No runnable implementation or qualified profile currently exists. An architectural claim, clean build, mocks, screenshots, health check, source-complete stage, or no-findings review is not a real fixture result.

## 1. Independent maturity axes

Track separately (a) design reviewed, (b) implementation and regression tests complete at exact SHA, (c) real environment qualification per named profile, (d) production operational readiness. A status record includes exact source and tree, merge candidate when applicable, implementation and contract digests, profile, allowed scope, environment/fixture identities, run/attempt/time, reviewed applicable checks, results and evidence. Missing infrastructure, operator, oracle, prerequisite or artifact yields **blocked/not run**; contradictory observations or uncertain recovery yield **indeterminate**; tests failing reproducibly yield failed. Never clear a required gate by reducing cases, substituting mocks, silently retrying, editing a receipt, or accepting stale results. A code change requires new applicable source-bound qualification; evidence from another head can be historical comparison only.

Keep staged integration acceptance separate from upstream product release gates. An implementation slice may complete with a documented unavailable environment only if its source/regression criteria and review really passed; it must not claim a real-execution or production gate passed. The target ledger and [foundation contract](../contracts/foundation.toml) never contain mutable status/acceptance flags. Separate reviewed evidence records bind exact source, immutable plan/invariant/request/profile and readiness target identity, reviewer, proof and applicable dependencies. Product gates unchanged.

## 2. Profiles and evidence truth

A supported profile is an immutable versioned combination of deployment topology, target/fixture class, provider versions, hardware capabilities, effect operations, trust/observer grades, isolation rules, limits, recovery plan and complete case inventory. Record actual installed (not intended) tools/images and physical wiring/calibration identity. Support list contains only profiles tested in real environments; an unknown vendor, architecture, OS version or device is not inherited by analogy. Profile changes are versioned and independently requalified.

| Profile family | Minimum demonstration | What it cannot claim |
|---|---|---|
| Diagnostic virtual/simulator | Deterministic local synthetic fixture, property/fault tests with real state transitions | Physical, protected human or native timing proof |
| Automated virtual | Real qualified VM host/guest, exact artifact, real VM provisioning, operation/case execution and disposal; distinguish genuine KVM vs other allowed acceleration | Physical workstation qualification |
| Interactive virtual | Same immutable runtime/substrate when required, real console and separately scoped external recovery, input/render and operator checkpoint cases | Genuine protected authentication from synthetic input |
| Maintained physical workstation | Dedicated actual machine, independent physicality, two real outputs for applicable product cases, out-of-band recovery, real hotplug/power/input/storage/network/audio observations as required, exact product runner + case evidence | Coverage of different unqualified hardware or arbitrary headless servers |
| Generic reference target | Independent non-Linura workload/OS, with real automated virtual lane and separately maintained non-Linura physical device/profile (e.g. server/edge) and its own oracle | Universal coverage or upstream product certification |
| Distributed / hybrid | At least two actual qualified site endpoints, mixed real/virtual resources, shared topology conflicts, clock uncertainty, partition/fencing, recovery and evidence integrity | A simulated second site as production HA proof |

For physical claims require mutually corroborating measurements: trusted enrollment, root-owned fixture record where consumer requires it, actual virtualization probe, boot / hardware inventory, gateway identity, wiring/port topology and independently externally observed effects. Reject simple self-reported physicality, video alone, merely reachable SSH, generic bare metal in place of workstation, virtual devices substituted for physical connectors, or a capture adapter that reports the same test producer's claim. Hardware-grade support is precise and bounded; do not imply certainty beyond the measurement model. Calibrate and test sensors, external power/capture paths, time correlation and measurement error. For display tests, capture externally and retain consumer-required native KMS/first-frame observations; these complement rather than replace each other. Verify actual link disconnect/reconnect if claimed.

## 3. Test families

Applicable slices must add positive, negative, fault/recovery tests and independent observations. The ledger records which milestone first establishes each capability, but inherited applicable regression gates remain required.

| ID | Qualification family | Required evidence, including denial/failure |
|---|---|---|
| LAB-Q01 | Contract / deterministic plan | Version/limits/canonical golden vectors, malformed/unknown input, overflow, graph cycles, profile substitutions, deterministic order and exact source selection |
| LAB-Q02 | Durable state and recovery | Model/property state-machine comparison, process kill at durable prepare/dispatch/receipt/commit and restore boundaries, torn/corrupt storage, ENOSPC, outbox replay, no false pass or empty-history reset |
| LAB-Q03 | Allocation and fencing | Simultaneous reservations, shared topology/port conflicts, quota exhaustion, unfair queue starvation checks, expiry/generation rollover, stale worker, cancellation and repeated reconcile; exactly one effective lease per exclusive group |
| LAB-Q04 | Isolation and authority | Unauthorized principal/effect, replay/expired grant, cross-namespace object/fixture/secret, path injection, forged runner, malicious payload, compromised DUT, network escape, resource pressure, operator revocation, no raw command or execution authority leak |
| LAB-Q05 | Artifact and provision | Pinned input/build/image/source/recipe, hash/manifest substitution, cache corruption, wrong binary/dependencies, wrong storage, lost upload, oversized archives, source outage/cold cache, verified offline closure, permanent missing object, fallback substitution, no stale evidence cache, VM overlay disposal/reset, checked installed candidate |
| LAB-Q06 | Evidence and oracle | Canonical manifest, actual source/host/DUT/observer/plan/attempt binding, time bounds, missing/extra/substituted stale bytes, malicious symlink/archive/media, contradictory results, independent semantic verifier replay, aggregation component completeness and private export/readback |
| LAB-Q07 | Automated virtual lane | Actual authorized VM host/guest and pinned runtime, positive and negative cases, recording and fault/recovery when required, unchanged upstream exact-source matrix; no silent acceleration or profile fallback |
| LAB-Q08 | Interactive lane | Real display/input, semantic/accessibility and latency checks, real authenticated operator checkpoints when required, protected input redaction, stale/denied/expired interaction, console lost/recovery, failure recording; complete applicable upstream interactive matrix |
| LAB-Q09 | Physical fixture and recovery | Independent physical identity, topology, calibrated controls and sensors, actual cold boot/reinstall, deliberate loss of control plane and OOB path, tested emergency stop/limits, ambiguous fixture quarantine and verified reset |
| LAB-Q10 | Real peripheral/measurement/fault | Independently observed physical link/power/input/network/storage/display/audio as applicable, genuine external controls, unplug/replacement/readback and conflicting/failed sensor, measured time uncertainty, no blind replay; safe fail-closed hard-stop and rollback/reimage as appropriate |
| LAB-Q11 | Consumer integration / parity | Linura A/B/C profile references at exact source, complete consumer inventories, genuine product verifier results and unchanged acceptance gates for a claimed consumer target; non-Linura independent consumer qualifies on same infrastructure without product-specific core code |
| LAB-Q12 | Distributed and hybrid | Real site pair; partitions, clock drift, lease split-brain, gateway/control crash, failover, shared resource conflict, delayed/duplicate/reordered messages, persisted fences, bounded safe local contingency and reconciliation |
| LAB-Q13 | Operational readiness | Install/upgrade/rollback, clean start, backup/restore and disaster drill, certificate revoke/rotate, graceful drain/emergency stop, disk pressure/retention/GC, referenced-input retention/restore and unavailable-source diagnostics, incident evidence and operator docs, telemetry/redaction and live resource budgets |
| LAB-Q14 | Load, efficiency, portability | Repeated bounded load and fault soak, matching quality/timing unchanged across optimization, memory/CPU/disk/bandwidth budgets, queue fairness and utilization, compatibility/cross-language and driver conformance; real hardware measurements with baselines and confidence |
| LAB-Q15 | Release integrity/security | Reproducible/pinned release build and SBOM, dependency/license review, change impact and independent security review, actual published provenance/download verification, matching released binaries/docs/profile support matrix, no missing mandatory gates |

## 4. Product-independent Lab verdict

A Lab completion record communicates requested/actual resource class, execution status, signed evidence inventory and acquisition integrity result. It must state whether infrastructure itself succeeded, failed or was blocked/indeterminate. Semantic verdict is separately emitted by the declared independent consumer oracle; if not present, not reproduced, or outside scope, report unqualified, never passed. For a demo generic profile, the independent oracle belongs to that profile and checks its real outcomes.

Linura Q11 physical status and Lab qualification identifiers are separate namespaces; LAB-Q11 in this document is **consumer integration/parity**, not Linura's Q11 release boundary. Current Linura implementation acceptance (A required; B optional; C required for its release boundary) is not changed. For upstream integration require exact revision, original prescribed guest/hardware profile and original output evidence; use the existing consumer checker. If Linura's product prerequisites are not implemented or hardware/operator unavailable, generic lab infrastructure can be qualified on other declared fixtures while Linura's particular integration stays blocked and no consumer support claim is made.

The mandatory planned-v1 target registry requires proof per target: actual standalone automated/interactive VM and maintained physical mechanism, Linura A/B/C, independent non-Linura physical/hybrid workload, real distributed sites, tenant isolation, conformance, measurable resilience and release closure. Earlier generic Lab progress is independent of consumer prerequisites; the full planned v1 release remains blocked until all mandatory target proofs are present or scope is explicitly re-approved. The Lab requirement to demonstrate B does not modify upstream B-optional acceptance or add B as an upstream C gate.

Do not make all consumers use Linura's schema or redefine their pass criteria. Product verifiers are reviewed independently of composers/producers, bound by digest, invoked with immutable evidence inputs and no actuator/export privileges. Treat missing or unverifiable signed/unsigned receipts according to explicit policy. Re-evaluate semantic output from evidence, not an unauthenticated pass bit; provenance alone is insufficient.

## 5. Measurable engineering and operational targets

Use [resource experiments](RESOURCE-EXPERIMENTS.md) for LAB-Q14 pressure
and scaling comparisons. Verify actual exposure under LAB-Q06 and apply
LAB-Q07–LAB-Q11 as appropriate to the fixture and consumer. Account for
failed, blocked and indeterminate attempts separately. Retain all mandatory
cases regardless of diagnostic sampling or fixture availability.

Before implementation of the applicable stage, freeze test workload, hardware/OS/toolchain versions, limits, units and acceptance thresholds in a reviewed profile/benchmark contract; compare like for like, report negative outcomes and variance. Initial suggested **engineering targets**, not achieved performance or guarantees:

| Measure | Starting target for reference qualification |
|---|---|
| Control safety | Zero unauthorized effects, double exclusive assignments, stale-fence accepts, blind ambiguous effect replays or false-qualified required cases across the complete reviewed model/fault matrix. |
| Durability | 100% of reviewed crash cutpoints produce valid recovery or explicit quarantine; committed receipts never silently lost; restore verification at every supported storage profile. |
| Local controller stress | At least 10,000 synthetic fixtures, 100,000 bounded queued case records and 1,000 mixed reservations/reconciliations in a declared repeatable stress profile; run inside enforced CPU/RSS/disk limits and report p50/p95/p99 and failures. Synthetic capacity is not physical throughput. |
| Operations | At least one 24-hour mixed virtual/physical soak on supported lab profiles with monitored resource budgets and repeated controlled failure/recovery; no false successful result, unresolved resources returned to pool, or quota overrun. |
| Tail timing | Report per-case and workflow p50/p95/p99 for queue, provision/dispatch, observer acquisition, cleanup and recovery. Preserve each consumer's original deadlines; fail/indeterminate if missed. Do not impose a universal physical latency target across devices. |
| Storage and media | Closed artifact coverage, verified retained-byte hashes and authenticated role/namespace; no uncontrolled root filesystem growth. Actual data budgets and retention defined per profile before running. |
| Portability | Independent non-Linura profile, physical and virtual, plus at least two compatible driver implementations or distinct real provider/environment profiles to qualify extension contract; no provider fallbacks without explicit profile. |
| DR | Exercise restore from independently verified backup; report actual RPO/RTO, including uncertain external effects and time required for reconciliation. Set and review supported deployment-specific objectives before v1. |

CI structure: deterministic fast checks on every change; model/property/fuzz and fault suites for affected contracts; exact-head + reviewed merge-candidate checks for release-impacting work; dedicated test-only fixtures for privileged/native cases via protected dispatch; nightly/scheduled diagnostic and soak runs as budget allows. Real restricted lanes never silently run on hosted mocks when infra unavailable. Independent review traces actual call paths and verifies source-bound failure evidence; exact-source report names missing prerequisite explicitly. Retained artifacts private except reviewed redaction/export.

Benchmarks must retain machine, software, workload, seeds, resource bounds and raw readings, with independent replay where feasible. No competitive or hardware throughput claim from synthetic tests. Do not treat cached builds or diagnostic subset runs as full qualification.

## 6. Release and support

Before a first production release: all applicable stage exit criteria and inherited LAB-Q01–LAB-Q15 satisfied on candidate; named deployable profile(s), authenticated install/upgrade/restore and operations docs, actual lab hardware demonstrations, independent security and licensing review, access and isolation drill, signed/provenanced artifacts and installation verification, documented limitations and supported ABI/API/schema ranges, private default evidence route, operator support/incident policy. Check all mandatory readiness targets in the foundation registry independently, preserve their actual proof and do not conflate them with the stage dependency graph. Freeze support claims per release and keep changelog/known limitations. A future physical profile or plugin must pass its own provider conformance, threat delta, real target tests and regression impact check. No global production-ready claim for unqualified combinations.
