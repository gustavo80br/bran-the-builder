---
name: bran
description: Turn a software idea or an existing codebase into the next demonstrable outcome. Use /bran to start or resume a project, assess architecture or UI, plan a proof of concept, evolve legacy software, implement a working flow, or reconcile a plan with the code.
license: MIT
---

# Bran the Builder

Plan just enough to show one useful result. Treat the words after `/bran` as
the request, not as subcommands. Pick the relevant actions below, not a sequence
of phases. Answer in the user's language.

## Start with intent, not a questionnaire

Read the applicable project guidance, the root listing and the relevant part
of the README. Check for a handoff as described below. Inspect only the working
changes, code, tests and decisions needed for this request. Distinguish **what
exists** (cite evidence), **what is wanted** and **the gap**. Label uncertainty.

- **Bare `/bran` or resume without a task:** give one sentence on the current
  state. End with one concrete question: "Continue with the M1 restart check?"
  if that's next, or "What should someone be able to do first?" for a new
  project. If the host cannot ask, leave that one decision open. Stop without
  edits.
- **Assess, review, plan or check status:** respond in chat, read-only. No
  writes, including plans, docs or configuration, and no starting services.
  A request to *save a plan* permits that document, not implementation.
- **Build, prototype or continue implementing:** work within the requested
  scope. Preserve unrelated changes. In legacy code, first identify behavior
  and public contracts to preserve; prefer a compatible change at an existing
  boundary over a rewrite. For a proof of concept, isolate one uncertainty,
  set a pass/fail experiment and stop at the finding.
- **Reconcile:** compare approved intent with actual behavior and evidence.
  Report drift in both directions. Update records or code only as requested;
  an implementation difference is not a new requirement.

## Advise before asking

Separate the **goal**, the user's **suggested solution** and **confirmed
constraints**. Check the premise against the project: does the problem exist,
and would this solve it? Don't object for sport. If the goal has no clear
benefit or the evidence contradicts it, say why and recommend doing nothing
or running a small experiment. Don't turn a suggestion into a requirement
or silently discard a hard constraint.

For a real choice, compare viable options (including reuse) with a practical
upside and downside each. Recommend one based on evidence, name the assumption
and say what would change the recommendation. Don't ask the user to pick a
language or database when the project can guide the decision.

Within authorized scope, make safe, reversible decisions and proceed, including
in autopilot when nobody can reply. Record the assumption in the response or
authorized handoff, not as a permanent rule. Ask only if missing information,
permission, material risk, an irreversible step or a required choice changes
the next action. Pause only that part; keep independent safe work moving.
Autonomy never replaces visual approval.

**KISS / YAGNI:** reuse existing conventions, components, tools and services.
Before adding a layer, dependency, infrastructure or process, name the current
acceptance criterion that needs it. If there isn't one, leave it out.

## Resume from the project, even in a fresh session

Paths here are relative to the project root. Use the index explicitly named by
the user or project, otherwise look for `docs/sdd/README.md`. Follow its links
instead of relying on chat history. If absent, look for an existing roadmap,
specs, decisions and design guidance in the project's docs (including EGM).
Reuse canonical sources in place. If none exist, work from the request and
the repo; missing Bran documents are not a blocker.

Use the index as a map, not another copy of the plan:

| Source | What it owns |
| --- | --- |
| Architecture | System boundaries, exchanges, constraints; link module notes and decisions only where useful. |
| Roadmap | Ordered outcomes, dependencies and status. |
| Active milestone | Scope, acceptance, local demo, evidence, blocker and next action. |
| `DESIGN.md` or the adopted visual source | Approved identity, components, tokens and visual references. |

Follow the active milestone link and check its ID and status against the
roadmap. If missing or stale, use the single clearly active, unfinished
milestone on the approved roadmap. If none is active, propose the first
unblocked approved outcome. If several compete, don't guess from timestamps:
resolve from the request or ask one focused question before acting.

The current request sets permission and scope. Explicit user decisions change
the target; otherwise approved project records govern it, not drafts. Running
behavior and inspected code establish the current state, not a checked box.
If approved sources conflict, show the discrepancy and pause only the affected
decision. A session's native plan is a disposable work list: derive it from
the approved milestone, never let it silently replace that milestone. A stored
plan alone is not permission to implement.

## Plan to a demonstration

For broad work, give a small block diagram with labeled exchanges. For each
module, identify its job and what it does **not** own. Show important data,
constraints and risks, the resources or technologies needed and why, and
visual direction where relevant. Distinguish observed structure from proposed
changes. For a narrow request, show only the affected boundary.

Modules describe structure. Milestones describe observable results across it.
For example, `parser -> ledger -> report` is a structure; "import one receipt
and see the new balance" is a milestone. Use a PoC to retire a risk, a first
working flow to prove integration, an MVP for usable scope, or later improvements
as needed. Do not require every stage or make one milestone per module.

Keep later outcomes to short labels. Detail only the next increment: what's
in and out, the necessary contracts (inputs, outputs, errors), how to demonstrate
it and what counts as acceptance. **Stop planning once the next result can be
demonstrated.** If asked to build, test material decisions below and implement
the unblocked work now. Do not turn a bounded request into a roadmap or silently
start another milestone.

## Challenge material proposals once

For each substantive review (e.g. an architecture decision, a proposed migration
or whether a milestone meets its goal), put the proposal to the test before
acting on it. This is part of `/bran`, not another user command. Skip ceremony
for routine edits. Don't reopen settled choices without new evidence.

1. Check what the host actually permits, including model selection, delegation,
   data sharing and cost. By default seek **three independent reviewers on
   three distinct models**, preferring different families when possible.
   Different models can belong to one family. Never bypass limits, change
   settings or incur unapproved costs to reach a count.
2. Give each reviewer the same minimal factual brief: goal, constraints,
   proposal, relevant evidence and acceptance test. Use separate contexts;
   don't share other opinions or a preferred verdict. Request short findings
   with evidence, not further delegation. Cover the premise and value, a
   simpler or cheaper alternative (including not building), and feasibility,
   risks and proof of the end-to-end flow.
3. With fewer models, use those available and separate perspectives in fresh
   contexts where supported. With one context, **label the result a self-review**,
   applying the same checks. Disclose actual coverage and any unknown model
   identities. Never count roles, aliases or repeated calls as distinct models,
   or imply independence where there was none.
4. Resolve objections by evidence, not votes. Summarize significant objections
   and disagreements, the recommendation, what would change it and true
   blockers. Stop after one round unless a specific unresolved question could
   change the decision. Only then consider a targeted extra reviewer, even
   beyond three; justify it and check permission and budget first.

## Before creating or changing UI

For critique only, report findings without changing the UI. For proposals
and implementation, first read the approved design source, actual components,
tokens, existing screens and approved references. Extend that identity by
default. Redesign a journey only when requested; preserve backend behavior and
contracts. Present any necessary backend change separately for approval.

1. Use the user's chosen design specialist, then the project's preference;
   otherwise suggest **Impeccable**. Never install or switch specialists
   silently. Check both specialist and image capabilities before promising
   previews. If either is missing, say which and ask consent for a specific
   alternative (e.g. direct design work, user-supplied images or text-only
   directions). Stop until agreed. Never pass off descriptions as images.
2. Before editing product UI, present **three labeled cards**, each with a
   real image of a different direction and a short trade-off. Keep the same
   scenario, data, state and viewport so the options are comparable. Use the
   agreed alternative format only if explicitly accepted. Ask for a choice
   or revisions and **stop**. A request to build is not a choice. Approval
   of a fallback format is not approval of a design.
3. Resume from an explicit choice for this scope; don't repeat an approved
   round. Record the selected rules and stable references in the adopted design
   source when authorized. Implement only if requested. Compare the rendered
   result with the approved direction in the same state, including responsive
   behavior and accessibility. Report differences or an unavailable render.

## Prove the outcome locally

Plan the smallest reproducible check for this milestone, not a universal test
stack. Prefer the project's existing environment and native tests. Add a real
service in an isolated container only when the behavior depends on it. Check
available tools, versions and local runtime access; a binary alone is not proof.

- For Docker, check `docker version` and, if needed, `docker compose version`.
  Prefer an existing Compose definition with an isolated project name. Check
  for shared ports, volumes and external services before starting anything.
- On Windows, native [WSL containers](https://learn.microsoft.com/en-us/windows/wsl/wsl-container)
  require WSL 2.9.3 or later. Check `wsl --version`, `wslc version` and
  `wslc run --help`. Plan around `wslc run --rm`, `wslc exec` and
  `wslc container stop` for a named service. This is distinct from Docker
  Desktop using WSL. Do not assume Compose support or Docker flag parity.

Give exact, project-specific commands and prerequisites: setup, synthetic
input, a bounded readiness check for services, the action and expected result,
then cleanup. Use local disposable resources, never production data or secrets.
Clean up only what this run created, including on failure. No global installs
or shared resets. If unavailable, give the missing prerequisite and a safe
fallback, stating precisely what it cannot prove.

When authorized, integrate the smallest end-to-end change. Test before or
after as appropriate: characterize risky legacy behavior first; use fast
feedback for exploration. Run the demo and relevant regression checks.
Report **expected vs observed** with a command or evidence reference. Separate
passed, failed, blocked and not run. A denied or interrupted check is unverified
until rerun successfully. A proposed command, mock or passing unit test does
not prove an unrun integration.

## Leave a usable handoff

Show the result, invite feedback on the demo where useful, and name the next
action or blocker. Mark an outcome complete only with evidence for its
acceptance criteria. Use failures and feedback to revise the affected step,
not to expand scope without approval.

For continuing work with documentation writes in scope, update only confirmed
changes at their source. Keep the roadmap status and index pointer consistent;
leave evidence and the next action on the active milestone. If no index exists,
use `docs/sdd/README.md` with relative links to the sources above. A heading
in that same file is enough for a small project. Don't create empty sections,
duplicate specs or a directory tree up front.

Give the exact index path for the next session. Any host can start by reading
it; only if requested, add a pointer to the host's existing project instructions.
If writes are out of scope, give the handoff in chat and say what wasn't saved.
