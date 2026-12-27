# Linura Lab — target architecture

**Status:** proposed foundation; not an implementation or support statement. The [stage ledger](contracts/roadmap.toml) is the implementation sequence; the [foundation contract](contracts/foundation.toml) enumerates design invariants and required planned-release readiness targets. [Qualification](docs/QUALIFICATION.md) defines the meaning of a supported profile. These plan registries have no runtime status or authority.

## 1. Purpose and product boundary

An experiment is an immutable request to exercise a candidate against a specified environment, using bounded mechanisms, and retain observations for a declared verifier. Linura Lab supplies the infrastructure that makes the experiment possible: allocation, preparation, execution coordination, external device control, measurement, reset and evidence custody. It is not an operating system, generic production cloud/fleet manager, universal computation runtime, autonomous agent organizer, or product release authority.

Design goals:

1. **General-purpose by contract:** arbitrary target OS/firmware/application combinations through reviewed profiles; virtual, physical and hybrid topologies; independent of GitHub, Linura, a model provider, and any specific cloud.
2. **Deterministic authority:** a request, workflow graph, prediction, test or artifact cannot grant effective control. Admission and effect dispatch are independent, authenticated, bounded and fail closed.
3. **Real effects, real evidence:** distinguish simulation, virtual guest, actual physical devices, external instrumentation, human action and unknown identity. The label of a fixture never establishes its evidence tier.
4. **Efficient orchestration:** reuse verified immutable inputs, capability matching, dependency-aware ready sets, bounded parallel operation and measured scheduling. Never reuse a pass or a live grant by cache hit.
5. **Recovery by design:** plan for DUT compromise, controller/gateway restart, ambiguous dispatch, power/network loss, missing sensors and exhausted storage. Restore and independently re-observe before reallocation.
6. **Standalone first:** one local installation is usable without a distributed service or agent runtime; distributed and multi-tenant operation must be explicitly qualified.
7. **Qualified breadth:** claims are tied to exact versions, named hardware/profiles, operator prerequisites and evidence; no comprehensive hardware compatibility by assertion.

The public integration boundary and reuse policy are in [BOUNDARIES](docs/BOUNDARIES.md). Security invariants in [SECURITY](SECURITY.md) constrain all stages, even before the implementation of distributed or multi-tenant extensions.

## 2. Context and trust topology

```mermaid
flowchart TB
    CLIENT[CLI / SDK / CI / optional external planner] --> API[Authenticated admission API]
    POLICY[Operator policy and reviewed profiles] --> API
    API --> CT[Controller: allocation and run state]
    CT --> DB[(Durable run and resource store)]
    CT --> QUEUE[Bounded dispatch and reconcile]
    subgraph SITE[Lab site — separate management plane]
      QUEUE --> GW[Enrolled site gateway / actuator broker]
      GW --> HV[Isolated VM host and launcher]
      GW --> OOB[Out-of-band physical controls]
      HV --> VM[Disposable virtual DUT]
      OOB --> PHY[Dedicated physical DUT]
      PHY --> SENS[Independent external sensors and observers]
    end
    VM --> CAP[Untrusted capture intake]
    PHY --> CAP
    SENS --> CAP
    CAP --> STORE[(Immutable bounded evidence and artifact store)]
    STORE --> VERIFY[Independent evidence verifier]
    VERIFY --> EXPORT[Evidence handoff and infra verdict]
    EXPORT --> OWNER[Product-owned case acceptance and release gate]
    OP[Authenticated human operator] --> API
    OP --> GW
```

Arrows denote capability boundaries, not unrestricted connectivity. The operator session at a gateway is a separately scoped session broker, not an arbitrary shell into controller or lab networks. A public CI job can submit bounded requests to admission; it must never acquire site credentials, host roots, power controls or privileged runner group access simply because a PR was opened.

**Independence:** controller, worker/gateway, DUT, evidence admission, semantic verifier and product release authority are distinct trust roles; in a local deployment some roles can share a host only with explicit isolation and a profile that permits it. A compromised DUT cannot be the observer or authority for its own external effects. For claims requiring independent physical sensing, externally powered, separately authenticated instrumentation with independently reviewed measurement and control dependencies is mandatory. A sensor reachable only via the compromised producer cannot corroborate that producer when independence is required. See [fixture and instrumentation model](docs/FIXTURES.md). Do not claim that a signature proves the observation is true; it authenticates a statement from a particular trust boundary.

## 3. Logical modules and responsibility

These are dependency boundaries, not instructions to create empty crates, distributed services or generic frameworks.

| Module / proposed Rust crate family | Owns | Explicitly does not own |
|---|---|---|
| `lab-contract` | Typed IDs, versioned lab wire schema, profiles, manifests, typed operation/result/error semantics | Product test meaning, universal entity graph |
| `lab-admission` | Authenticated principal binding, namespace policy, planning/quotas, exact request authorization and approval linkage | Product runtime permissions or general identity provider |
| `lab-controller` | Run lifecycle, durable phase transitions, allocator, leases, dispatch/reconcile, cancellations | Generic build engine, arbitrary job scheduler for production |
| `lab-store` | Lab-specific transaction persistence, operation receipts/outbox, immutable references, migration | Generic version-control/database engine |
| `lab-fixture` | Inventory, topology constraints, health, capability grades and capability generation | Product compatibility/support rules, authoritative host administration |
| `lab-gateway` | Site enrollment, authenticated session, scoped commands, local interlock and stale-lease rejection | Global release decisions |
| `lab-worker` | Isolated artifact staging, bounded runner invocation and resource enforcement | Host admin credentials, cross-run grants |
| `lab-adapters` | Narrow provider translation: virtualization, boot, remote console, HID, switches, instruments, storage and network fixtures | Generic host OS-control plane, driver-independent qualification logic |
| `lab-evidence` | Capture staging, artifact validation, provenance and execution record, verifier invocation, immutable transport/custody | Substituting its own pass for product semantics |
| `lab-api`, `lab-cli`, UI and CI integrations | Submission, monitoring, sessions, evidence references, cancellation, scoped diagnostics | Direct privileged adapter access or verdict override |
| Product/profile packages (external) | Complete case inventory, pre/postconditions, product semantics, qualification gates and approved runner/verifier artifacts | Lab allocation and actuator ownership |

Inward dependencies: domain contracts and bounded value types; domain service logic; persistence and transport implementations at the outside; providers depend on narrow ports. Application composition roots wire concrete dependencies. Product-specific adapters may depend on public lab interfaces, but core never imports a given product's source, private internals, agent semantic engine or CI vendor. Keep a small modular monolith initially; split gateway/worker/verifier where privilege or failure boundaries require it, not to imitate a cloud platform.

## 4. Canonical domain model and versioning

| Entity | Identity and meaning |
|---|---|
| Workspace / namespace | Owning principal, retention, budgets, admission scope |
| Candidate | Source repository/immutable archive digest, commit/tree if applicable, build recipe, toolchain, dependencies, image, binary digests and provenance |
| QualificationProfile | Versioned immutable profile, ordered case inventory/oracle references, target class, required capabilities/evidence grades, bounds, recovery and operator requirements |
| QualificationRequest / Plan | Immutable exact candidate/profile/case selection, topology, limits, dispatchable typed effects, verification and reset contract; plan is not authority |
| Run / Attempt / Case | Stable run ID, distinct attempt IDs (including retry and shard lineage), exact case definition/variant ID and execution state |
| Site / Fixture / Port | Stable enrolled logical identities with generations, measured inventory, exclusive owner, capabilities and topology; a transport name is not a device ID |
| Reservation / Lease | Resource set, fixture generations, holder, expiry and monotonically fenced ownership epoch; lease is not an effect grant |
| EffectAuthorization / Operation | Exact subject, plan hash, resource generation/epoch, bounds, single-operation nonce, validity, policy decision and phase; separate dispatch identity |
| Observation | Typed value and units, observer identity/version, subject, method, acquisition time/uncertainty, grade, nonce and artifact reference |
| Evidence bundle / Verdict | Closed artifact inventory, digests, execution identity, independent verifier version and output; infrastructure and consumer semantics separate |
| Recovery record | Uncertain resource state, permitted recovery action, new observations, cleanup/disposal and admission decision; preserved even if run fails |

Static schemas bounded by byte counts, nesting, cardinality, string length and integer limits. Version major semantics explicitly; reject unknown effect types, required policy fields and incompatible versions; optional additive read extensions require explicit compatibility tests. Canonical wire encoding, domain-separated hashing, signing and algorithm agility receive ADRs and cross-language golden vectors before freezing. Do not hash an unordered map's iteration order or use a digest as a bearer credential. Use established crypto and protocol libraries. Record schema and adapter versions in every durable result; migrations are forward/coherent and backup-restore tested.

A plan is a narrowly scoped finite DAG of **qualification cases and fixture actions**, with immutable dependencies, deadlines, expected observations and cleanup requirements. It is not a new general workflow language. Complex builds, scientific computation, agent plans and product transactions run in external systems as versioned inputs/case programs. No hidden loops or dynamically extended ordinary effects: discoveries can request a new plan subject to fresh admission. Separately authorized bounded reconciliation/recovery may retry safe queries/operations within explicit limits; it never silently expands case scope. Typed case expansion is bounded and deterministic.

## 5. Admission, allocation and execution lifecycle

```mermaid
stateDiagram-v2
    [*] --> Submitted
    Submitted --> Validated
    Validated --> Queued
    Queued --> Reserved
    Reserved --> Preparing
    Preparing --> Running
    Running --> WaitingHuman
    WaitingHuman --> Running
    Running --> Collecting
    Collecting --> Verifying
    Verifying --> Finalizing
    Finalizing --> Completed
    Reserved --> Reconciling
    Preparing --> Reconciling
    Running --> Reconciling
    WaitingHuman --> Reconciling
    Collecting --> Reconciling
    Verifying --> Reconciling
    Finalizing --> Reconciling
    Reconciling --> Finalizing
    Completed --> [*]
```

Pre-admission rejection, queue cancellation, timeout and resource unavailability before an effect are terminal outcomes with audit records; the diagram shows the main active lifecycle. Attempt phase, infrastructure outcome, case evidence disposition, product verdict (if returned externally) and fixture reuse status are orthogonal. The [control contract](docs/CONTROL.md) specifies separate attempt and fixture lifetimes, grant/operation boundaries and distributed activation. Quarantine is a fixture/resource disposition, never a run phase:

- Outcomes: success, failed, blocked, canceled, indeterminate and rejected. Record not-run, skipped-by-reviewed-applicability, missing evidence and denied actions explicitly. A required case cannot become passed by skipping, timing out or bootstrap success.
- An active cancellation stops new non-recovery effects and triggers bounded reconciliation; it does not erase uncertainty or magically power down/reset a fixture.
- Completion closes immutable evidence/failure records and cleanup ownership. A run can be completed with a quarantined fixture and an indeterminate result. Release of a resource requires a separately recorded verified-safe disposition. Never return an uncertain fixture to the free pool.
- A retry is a new attempt with fresh identity, inventory, lease, grants and observations. A new independent case may receive a fresh deadline only when permitted by the consumer contract; it cannot renew an existing original protected confirmation/case/observation window. Replaying a transport request is only legal for the same operation idempotency key and known-safe protocol; an unknown non-idempotent physical effect is observed, not blindly replayed.

**Effect sequence:** authenticated submission → validate schema/limits/profile/candidate → deterministic capability match → policy approval where required → atomic reservation and durable intent → fresh fixture identity/health and scoped grant → bounded gateway dispatch → independent observations → durable outcome/reconcile. At the last live actuator boundary check identity, expiry, generation, epoch, operation, allowed parameter range and interlocks again. Producer success cannot be used as observation.

Each fixture mutation persists a prepare record, one-use operation identity and expected postcondition before crossing the effect boundary (including durable deduplication at the last gateway). Every effectful preparation, cleanup and recovery uses separately authorized scoped operations. Accept at-least-once transport, not fictional exactly-once hardware effects; if a response is lost, reconcile using independent sensing. Transactional inbox/outbox and idempotent durable writes persist across controller restart. A device lacking native fencing is reachable only through a single strongly fenced gateway; if exclusive actuator ownership cannot be established, quarantine and demand local operator intervention. Expiry alone is not proof of safe control transfer.

## 6. Fixture discovery, topology and resource scheduling

Fixtures are dedicated declared test assets, not arbitrary personal/work/production machines. A topology binds ports, cables, capture channels, power outlets, network segments, storage media, measurement tools, host/guest relationships and exclusive/shared resource groups. Device identities carry stable enrollment and fresh generation/boot, not IP address, connector name, serial alone or label. Record confidence, source and calibration status of observations; conflicting facts block matching.

A profile asks for typed capabilities and required grades: virtualization technology and acceleration, guest architecture/limits, actual physicality, display modes and outputs, real electrical disconnect, HID, audio, network, power and recovery channels, observability, physical sensor calibration, operator availability, etc. Hard constraints are never optimized away. Reserve the complete alias-aware conflicting resource closure, including support groups, independent recovery capacity, observers and cleanup headroom, atomically within each authority domain. Cross-domain activation requires a complete valid set of holds and fencing; incomplete holds/decision do not authorize work. Partial delivery or effects can still occur and require independently reconciled recovery, not assumed hardware atomicity. Inventory changes invalidate incompatible plans/grants; hotplug intentional within an authorized case uses predeclared allowed transitions and fresh generations.

Use a deterministic, indexed capability matcher and canonical tie-break by policy, priority/fairness, age, locality, declared cost and stable IDs. Record why a candidate was accepted/refused (subject to privacy). Distinguish queue deadlines from original case/confirmation windows. Use quotas for RAM/vCPU, disk bytes/IOPS, bandwidth, video, process/PID count, labor, fixture time, concurrent hazards and power/thermal budgets. Each site enforces physical constraints locally. No model-selected bypass or unbounded search; later optimization must be measured versus the deterministic baseline.

Preserve an independent recovery channel and circuit limit; reserve the whole electrical/switch dependency group when testing failures. Capacity and health facts are refreshed before use and after reset; fairness or busy resources must not cause fallback to a weaker evidence class.

## 7. Execution mechanisms and profile grades

| Class | Mechanism | Evidence grade / caveat |
|---|---|---|
| Simulated | Mocked driver, virtual device model or digital twin | Driver/model development only; never physical evidence |
| Virtual automated | QEMU/KVM or other reviewed hypervisor adapter, per-attempt disk overlay; headless orchestration with optional capture | Guest versus host identities, acceleration and dependencies explicitly observed |
| Virtual interactive | Same pinned virtual candidate; isolated console/accessibility/session and input automation | Real human checkpoints remain human; a replayed click or screen match cannot imply authorization |
| Physical | Dedicated workstation, server, edge board, appliance or device; enrolled OOB control and sensors | Independent physical identity and capability evidence; destructive tests need recovery contract |
| Hybrid | Multiple virtual/physical nodes + shared networks, sensors and test equipment | Per-node evidence grade, real topology, synchronized observation windows; never promote mixed evidence wholesale |

A/B/C are **Linura profile aliases**, not immutable universal lab tiers. A profile may define several grades and gates; explicit capability claims are matched per case. An ordinary bare-metal cloud machine is not automatically a suitable workstation fixture. Do not substitute virtual hotplug for physical disconnection or virtual firmware for real boot.

Initial QEMU/KVM provisioning uses product-owned launchers through reviewed entry points when they exist. Build inputs come from external CI/build systems or immutable supplied artifacts. Generic profiles may use reviewed provider tools, disk overlays and pinned images. Source executing inside a disposable guest cannot run on the lab host as root. Physical candidate installation uses dedicated media/disks, isolated network, independently reachable out-of-band controls and a tested recovery image. Never run destructive cases on contributor machines or format a caller-provided disk path.

Interactive session broker binds operator, run/attempt, guest or physical console and role/expiry; separate observer and recovery channels. Use exact semantic UI anchors/accessibility when available, stable input/screenshot scripts otherwise, deterministic thresholds and timing bounds. Automated input (including external HID) is not human authentication. Pause for genuine protected approval where contract requires it, suppress credential capture, use independent postconditions, and cancel/reconcile on expiry/denial.

Physical adapter capability families and evidence grades are catalogued in [FIXTURES](docs/FIXTURES.md): compute/VM/edge, boot/media, display, HID/accessibility, USB/storage, network/radio, audio/media/sensors, power/environment, controlled faults and mixed topology. Specific supported operations require conformance, safety commissioning and real measured capabilities. Each adapter declares what it **actually** affects and measures: emulated input versus physical input, logical disable versus electrical disconnect, commanded power versus measured power. Hardware safety limits and manual interlocks cannot be bypassed by any runner/plugin.

## 8. Adapter and integration contracts

Logical ports: `inventory`, `preflight`, `prepare`, `observe`, `apply`, `cancel`, `reconcile`, `reset`, `capture` and `health`. Not every adapter supports every port; unsupported capability is explicit. A provider advertises versioned supported operations, required privilege, real-effect grade, concurrency/resource group, deadlines, idempotency, timeout behavior, observer independence, cleanup and calibration requirements. Input and response schemas closed/bounded for privileged operations. No arbitrary command string, host path, endpoint, URL or credential from candidate data. Approved case runners are digest-pinned on trusted runner images with declared ports/capabilities, while arbitrary candidate code runs inside the isolated DUT. Third-party tool integration is out-of-process where risk warrants, with bounded protocol, permissions, resource restrictions, output sanitization and conformance suites. Plugin installation requires separate admin approval; a job can never load a plugin itself.

Product adapters consume existing profile/case inventories and runners at an exact product revision. Preserve the original product verifier and format; do not translate missing fields into success. A generic Lab execution record is separate from an upstream execution envelope. Adoption may attach a digest-linked lab receipt, never overwrite upstream envelope provenance, case IDs, native authority or release flags. Reuse existing schedulers/build runners/verifiers behind narrow interfaces where they meet invariants and are available, but do not require any particular external framework.

## 9. Data, provenance, evidence and confidentiality

Use a lab-specific relational state model initially (transactional embedded store on one controller, with durable operation/outbox and migration tests). A measured need plus reviewed consistency ADR precedes multi-controller database adoption. Use a content-addressed artifact interface with local filesystem storage, then optional object backend. Not a new database/object store/cryptographic system. Atomic state updates plus immutable byte verification: write staged bytes, validate type/size/names and closed inventory without following links, store immutably, verify readback/hash, then seal manifest; database references only published objects. Handle orphaned objects, partial upload, garbage collection, tombstones, legal hold and retention independently; never delete referenced active evidence. DB transaction alone cannot commit a remote object; durable intent, actual object readback and reconciliation precede sealed reference. Scope private cache/deduplication to trust namespace to avoid equality leakage.

The [immutable input availability contract](docs/ARTIFACTS.md) refines this same store for reviewed multi-source acquisition, durable reference retention and offline byte staging; input eligibility, custody and consumer verdict remain separate. A cache is not an availability guarantee.

The [evidence contract](docs/EVIDENCE.md) specifies independent outcomes, expected artifact inventory, immutable custody, aggregation/readback and privacy. Execution records bind source/tree/archive, candidate/build/image digests, profile and case versions, plan, run/attempt/shard, actual runner and DUT identities/boot/generations, topology and capabilities, site/gateway/adapter/toolchain versions, operator references, operation sequence, time evidence, artifact manifest and verifier identity. Record host and guest separately; aggregate exact components via canonical closed manifest. Use monotonic time per clock/boot for deadlines and record wall time offset/uncertainty for cross-device correlation. Preserve original deadline windows after interruption, do not manufacture cross-host total ordering or compare unsynchronized clocks as exact.

Provenance distinguishes immutable build/substrate bytes (cacheable only on full identity) from per-attempt dynamic state, approvals, environment observations, and accepted results (never cache as fresh truth). Signals from a compromised DUT are marked lower trust until independently corroborated. Sign/verify manifests with scoped keys; authenticate producer and observer identity from transport and enrollment, not self-reported labels. Observation authenticity, coverage and semantic correctness are separate. An independent verifier with approved code, immutable input and no actuator or publishing credentials recomputes admissibility; a product verifier derives the domain-specific claim. Unknown or missing artifacts stay unqualified. A generic Lab verifier can reject or admit acquisition provenance without claiming upstream acceptance.

Separate evidence admission from publication, retention and release privileges; private by default, redacted exports only through authorized selection with audit and revalidation. Use streaming, chunked bounded artifacts, resumable transfer with hash verification, per-run quotas, protected verifier memory/CPU limits and re-opened immutable staged bytes. Evidence parsers run in a sandbox without sensitive credentials. No protected input, secrets, tokens, raw environment dumps or unnecessary personal footage as evidence; keep authentication events as scoped references. Sensitive metadata, identifiers and media must not leak through public CI status/links.

## 10. Deployment, distribution and recovery

- **Local:** one controller, single transactional database, local artifact backend, isolated qualification host and disposable guest. Explicit management/recovery separation; no mandatory cloud or internet after setup if inputs available.
- **Remote:** controller and one or more dedicated sites, outbound mutually authenticated gateway connections, separate management network, independent physical control and monitoring. Workers fetch signed bounded requests and stage untrusted bytes in isolated environments; controller does not accept arbitrary site claims.
- **Distributed:** single effective authority for each resource set; site/namespace ownership, fenced leases and durable epoch changes. Do not construct a new consensus system; use proven transactional/consensus-backed primitives where HA is needed. Reject cross-site bookings when allocation cannot be made safe; prefer availability loss over split-brain interlocks. Persist a complete activation decision binding all independent holds, or use one effective transactional allocator; only actual valid fencing/closure permits work. Restored state cannot revive epochs or live authority. On partition, stop new ordinary effects whose authority is unavailable, permit only preauthorized locally safe contingency/reset under its own bounded policy, record ambiguous effects and quarantine until reconcile. No remote command queue may replay after lease loss. A site's local emergency stop is independent of control connectivity.
- **Multi-tenant:** distinct trust domains, namespace budgets, artifact credentials/keys, access policy and fixture cleaning, with no cross-tenant host reuse until qualified. Multi-tenant hostile physical targets are separate profiled support decisions, not a v0 assumption.
- **Operations:** metrics, traces and logs with redaction; doctor/preflight, health/drain, manual emergency stop, backup/restore, upgrade/rollback, certificate rotation, incident response, storage accounting, pinned toolchains and reproducible deployment. Security isolation and resource admission are minimum conditions rather than late hardening. [Operations](docs/OPERATIONS.md) specifies physical layout and activation checks.

First-party Lab code uses Rust by default; adapters invoke existing tools as separate reviewed mechanisms rather than reimplementing hypervisors or hardware stacks. Keep control paths small and bounded. APIs/CLI must be versioned and use documented authentication; interactive UI may be developed after core and must expose real status, missing prerequisites, resource wait reasons and evidence references. Monitoring is not authority.

## 11. Efficiency and evolvability

[Resource experiments](docs/RESOURCE-EXPERIMENTS.md) separate the controller,
build and execution host, device under test, and measurement costs. The existing
allocator protects recovery capacity across shared bottlenecks. The gateway
applies only admitted test effects. Independent observers establish actual
exposure and restoration. A consumer owns its workload, thresholds, diagnostic
mix and acceptance. Lab can test small targets on a larger host without
treating host capacity as a product requirement.

Incremental candidate impact selection for development diagnostics only; consumer-owned complete matrices remain required for qualification. Deduplicate jobs by exact immutable request identity without collapsing distinct attempts or independent verifier runs. Cancel superseded development work only after safe cleanup; preserve required release/recovery runs. Pin and verify build caches, immutable base images and drivers, use overlays, queue quotas and bounded parallelism under topology constraints. Cache eviction protects referenced evidence; no silent spill to unrelated filesystems. Stream logs/video with strict bounds; request only necessary measurements, preserve original proof requirements and avoid lossy conversion of normative evidence. Measure p50/p95/p99 queue, allocation, preparation, dispatch and recovery latencies with error/coverage rates, memory, CPU, disk, bandwidth and fixture utilization; do not optimize by weakening cases, timing windows, independence or safety.

Analytics or external agent systems may propose test selection, scheduling weights, new cases or hardware experiments. A reviewed change receives an immutable plan/profile revision and same admission/verification path; no direct actuator handles, self-approved verifiers, autonomous privilege expansion or learned outcome promoted as truth. General knowledge, memory, agent coordination, semantic version evolution and adaptive computation belong outside Lab. Store only lab operational history and evidence required for resource control and qualification.

## 12. Architectural sources of truth

- [Boundary and reuse contract](docs/BOUNDARIES.md).
- [Control](docs/CONTROL.md), [physical fixtures and instrumentation](docs/FIXTURES.md), [evidence](docs/EVIDENCE.md).
- [Machine-readable foundation invariants and release readiness targets](contracts/foundation.toml).
- [Security and trust](SECURITY.md).
- [Qualification matrix](docs/QUALIFICATION.md), [operations](docs/OPERATIONS.md).
- [Engineering standard](docs/ENGINEERING.md) — cross-project engineering, CI and review invariants.
- [Decision record](docs/adr/0001-foundation.md), [roadmap](ROADMAP.md), [machine-readable stage ledger](contracts/roadmap.toml).

Protocol encodings, database schema, provider operations and profile values become authoritative only after their own reviewed ADR/schema, implementation and exact-source tests. This document is not a support flag, authorized command list, provider certification or permission grant.
