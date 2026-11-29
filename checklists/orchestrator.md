# Orchestrator checklist

## Before opening a wave

- [ ] Outcome, non-goals, and deadline are written.
- [ ] Roles and permissions are named.
- [ ] Plan path and evidence path are chosen.
- [ ] Admission check: CPU, memory, disk, ports, quotas, reviewer.
- [ ] Write lease and port leases are available.
- [ ] The operator has approved the wave.

## For each conversation

- [ ] Brief is a file and is self-contained.
- [ ] Role, scope, lease, and stop conditions are explicit.
- [ ] Plan is approved before execution.
- [ ] Registry record is created.
- [ ] Heartbeat interval and stall threshold are set.
- [ ] Worker has a read-only path or a leased write path.

## During execution

- [ ] Poll with backoff; do not tight-loop.
- [ ] Check evidence paths, not just status text.
- [ ] Watch for collisions, orphan processes, and resource pressure.
- [ ] One nudge at 10 minutes quiet; mark stalled at 20.
- [ ] Stop after the same failure twice.

## At handoff

- [ ] Report, execution log, changed-files, verification, and captures exist.
- [ ] Claims map to artifacts.
- [ ] Lease is released.
- [ ] Temporary app/browser/process is stopped.
- [ ] Registry and plan index are updated.
- [ ] Integration queue is ordered by risk.
