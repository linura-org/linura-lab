# Resource experiments on isolated fixtures

**Proposed application of LAB-I14 and LAB-Q14.** Extend the existing finite
case plan, fixture capabilities and evidence inventory. This design activates
no driver, new readiness target, purchasing requirement or CI gate.

## Separate the four budgets

| Subject | What admission must account for | Evidence to retain |
|---|---|---|
| Controller and gateway | State, journal, leases, observer health, emergency stop and recovery reserve | Actual available capacity, latency and independent recovery reachability |
| Build and execution host | Compilation, image staging, hypervisor overhead, concurrent workloads and contention | Host inventory, reservations, isolation, quotas, pressure and throttling |
| Device under test (DUT) | Actual guest or physical capacity, workload, permitted stress and expected relief | Configured limits, independent readback, achieved pressure and capacity after restoration |
| Measurement and custody | Sensor, capture, verifier, transfer, retention and cleanup overhead | Sampling cost, missing intervals, uncertainty, storage high-water mark and final readback |

For each shared bottleneck, use the [allocator](CONTROL.md) to count committed
usage, overlapping peak demand and protected reserve against fresh usable
capacity in the same units. Count shared resources once by identity. Include
overlay growth and pending cleanup. Where components share a host, isolate
their allocations and prove the recovery path survives loss of the target.
Unknown capacity or insufficient reserve blocks admission. Queue or serialize
eligible work before scaling the host. Never shrink a requested DUT, disable
capture or spend the emergency reserve to fit a run.

## Plan and execution

1. The consumer selects the workload, candidate sizes, priority mix, case
   semantics and pass limits. Keep required cases outside discretionary
   sampling. A changed allocation, acceleration mode, workload or pressure
   schedule is a distinct variant. Never loosen a pinned consumer launcher.
2. Compile a bounded grid of explicit values with units, repetitions, seeds,
   phase triggers, observed baseline, allowed delta, maximum duration,
   cooldown, stop conditions and restoration checks. Bind each to the
   existing run, case, attempt, fixture generation and observer identities.
   Check the expanded case count, simultaneous composition, time, storage,
   power and cost limits before reservation. Reject overflow, unbounded
   maxima, unsafe overlaps, unknown units and unsupported grades.
3. Start from a verified clean fixture. Run a matched baseline, single-axis
   changes, selected combined limits, pressure and relief, then a clean
   control again. Separate cold from warm trials. For paired comparisons
   keep unrelated inputs constant, balance order and record seed and reset
   state. Optional history is an explicit consumer input isolated per trial.
4. Use [existing gateway checks](CONTROL.md) at each effect. Independently
   confirm the intended phase, target identity, applied constraint, measured
   exposure and time window. Log requests, acknowledgements and observations
   separately. Keep the observer and out-of-band recovery outside the fault.
   If a trigger is missed, do not inject late or extend the consumer deadline.
5. At relief, cancellation, timeout or restart, stop further ordinary effects
   as appropriate, reconcile ambiguous operations and use bounded authorized
   recovery. Verify baseline limits, workload termination, topology, health,
   sanitization and recovery readiness before reuse. Quarantine on uncertainty,
   even if the guest appears healthy. Retain the original attempt.

## Instrumentation by capability

Use [enrolled fixture capabilities](FIXTURES.md) and the existing adapter
ports. Resolve effects to dedicated resources by identity. Test jobs never
receive host commands, actuator handles or arbitrary paths.

| Constraint or disturbance | Bounded method to qualify | Independent check and important distinction |
|---|---|---|
| CPU and memory | Disposable VM sizing, isolated workload quotas such as Linux cgroups v2, bounded contention or memory pressure | Compare guest inventory, actual accounting, throttling, stalls, swap and kill events. CPU quota differs from core count. A process cap differs from low physical RAM. |
| Storage | Dedicated disposable volume with capacity, I/O delay or throughput limits and bounded fill | Verify free space, latency, errors and post-reset state. Keep journal, evidence and management storage outside the fill target. |
| Connectivity | Isolated test segment with delay, loss, partition and restoration | Correlate endpoint and independent peer measurements. Keep management and stop paths reachable. |
| Power and temperature | Approved operating limits and independent sensors on eligible fixtures | Verify delivered power or actual throttling and cooldown. Never bypass thermal protection. Simulated signals cannot prove physical behavior. |
| Device loss and replacement | Enrolled hotplug-capable links with guarded disconnect and reconnect or substitution | Check link, identity, generation and external effect. A replacement cannot inherit an earlier grant. |
| Recovery and scale | Step down, ramp up, burst and oscillate within approved limits, then repeat with higher concurrency | Observe delivered capacity, useful throughput, queue fairness, recovery time and residual contention. Separate load from measurement cost. |

Qualify individual mechanisms before combining them. For example, first prove
isolated I/O delay and target link loss separately. Combine them only with
reviewed joint bounds, trigger order, independent sensing, interlocks and a
surviving stop path. A combination may exceed a shared resource or remove the
only observer even when each fault alone is safe. Follow [site safety](../SECURITY.md)
and reject such a plan before dispatch. Tests of controller failure itself
require their own isolated topology and independent contingency.

## Evidence and negative controls

Extend [acquisition records](EVIDENCE.md) with requested, enforced, observed
and restored values per subject, phase, timebase and measurement grade. Retain
raw bounded samples, gaps, clock uncertainty, dropped events, adverse outcomes,
observer overhead and effective duration. Separate host contention from target
pressure. Compare with the profile's prespecified tolerances and report sample
counts and dispersion under [qualification rules](QUALIFICATION.md).

| Injected case | Expected disposition |
|---|---|
| Requested guest differs from actual inventory or an interactive prerequisite is missing | Refuse the affected run. No downgrade to a different guest or automated substitute. |
| Limit acknowledged but never reached, stale counter after reboot, or a required exposure window cannot be established | Mark exposure unproven. Preserve observed failures and do not count the attempt as successful coverage. |
| Correctly observed target exhaustion with healthy independent capture | Retain valid adverse evidence. Consumer verifier decides whether the behavior met the case expectation. |
| Unplanned host exhaustion, observer loss or capture overflow | Report infrastructure failure or indeterminacy separately. Do not infer the target minimum from this attempt. |
| Lost acknowledgement, expired lease or incomplete restoration | Reconcile without blind replay. Keep unresolved resources quarantined across restart. |

A complete Lab experiment reports delivery and measurement quality. Only the
consumer can assess its product's minimum, adaptation quality or support.
Lab's own capacity claim uses the same method on Lab components under the
existing resilience target. Never import a product's sizing table as a default
Lab requirement.
