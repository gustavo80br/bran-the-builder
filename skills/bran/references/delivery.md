# Prove a usable outcome

Start from accepted constraints and the active outcome. Name the smallest
real action someone can try, its input, expected result and a meaningful
failure. Prefer existing code, tools and tests. In legacy work, characterize
risky behavior and public contracts before changing them. Tests can come
before or after as appropriate. For a PoC isolate one uncertainty, run a
pass/fail experiment if authorized and stop at the finding.

## Choose a local check

Use the project's native environment when sufficient. Bring up an isolated
real dependency only if the behavior requires it. Check versions, runtime
access and the target environment, not just the presence of a binary.

- Docker: check `docker version` and, for Compose, `docker compose version`.
  Prefer existing definitions with an isolated project name. Check ports,
  mounts, volumes and shared dependencies first.
- On Windows, [native WSL containers](https://learn.microsoft.com/en-us/windows/wsl/wsl-container)
  require WSL 2.9.3 or later. Check `wsl --version`, `wslc version` and
  `wslc run --help`. For a named service check the installed syntax for
  `wslc run --rm`, `wslc exec` and `wslc container stop`. This is distinct
  from Docker Desktop on WSL. Don't assume Docker flag or Compose parity.

Give project-specific prerequisites and exact steps for setup, synthetic
inputs, bounded readiness, the action, expected output and cleanup. Use
disposable local resources, never production data or secrets. Clean up only
what this run created, even on failure. No global installs or shared resets.
If blocked, give a safe alternative and state precisely what it cannot prove.
Planning a check doesn't authorize starting services.

## Integrate and verify

Run the actual user path and relevant regressions, including a negative case.
Check the diff against the same boundaries, data contracts and decisions that
shaped the approach. A unit test doesn't prove a real integration. A screen
with copied data doesn't prove it uses the system. For persisted state, read
from a fresh process; for UI, interact with the running product.

Report commands or stable references with expected vs observed behavior.
Separate passed, failed, blocked and not run. Fix in-scope regressions and
repeat affected checks. An interrupted or denied check remains unverified
until successfully rerun. Stop a release claim if an approved constraint or
acceptance check is unmet. Preserve evidence and next action in the authorized
project records; a successful run does not grant permission to publish.
