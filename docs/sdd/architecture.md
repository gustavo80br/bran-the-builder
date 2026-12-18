# Bran architecture and decisions

[Engineering map](README.md)

## How a request works

The installable unit is [the whole skill directory](../../skills/bran). The host
discovers its metadata and loads the core instructions on activation.
There is no Bran service, background process or private project database.

1. The host supplies the request, available tools and permissions. The model
   interprets the request against the target project's code and guides.
2. The skill guides the response. A broad new idea gets a proposed design
   and ordered outcomes. In an existing system, the model traces the relevant
   flow or resumes from accepted records. A narrow request stays narrow.
3. The host can run authorized changes and checks. Confirmed decisions and
   evidence belong in the **target project's** own sources. This repository's
   `docs/sdd/` describes how to develop Bran, not what to copy into that project.

## Package boundary

For the local MVP we chose a short [decision core](../../skills/bran/SKILL.md)
plus plain Markdown guides for [project records](../../skills/bran/references/project.md),
[specialists](../../skills/bran/references/review.md),
[visual work](../../skills/bran/references/ui.md) and
[delivery](../../skills/bran/references/delivery.md).
Intent, authority and mandatory stops stay in the core. It routes to the
relevant guide relative to the installed package, not the target checkout.
A missing guide blocks the affected work rather than silently weakening it.

This keeps one entry point without making every small task a design review.
Reading files costs an extra lookup. We haven't measured a token saving or
shown that dedicated profiles would be better. Native specialists must fit the
available inputs: a profile waiting for another process's artifacts cannot
substitute for an assessment. Reading EGM documents doesn't request EGM.

## Accepted decisions

- **One entry point.** Keep `/bran` usable without a sequence of commands
  or a particular host's orchestration features.
- **Recommend before asking.** Challenge the proposed solution against the
  goal. Prefer reuse and reversible assumptions (KISS); ask about choices
  that change the next action rather than interviewing for a complete spec.
- **Align before commitment.** A new idea invites two adjustable maps, not
  implementation. When an existing direction is disputed, first protect the
  core contract and weigh the alternatives. A factual correction isn't consent.
- **Choose from images.** A design specialist and a renderer are separate
  capabilities. An optional tool must not block a local comparison. Require
  real previews and a selection before changing the product UI.
- **Deliver something usable.** Each milestone gives someone an action they
  can try, such as a CLI command or a basic screen. A completed task list
  cannot demonstrate that the parts work together. Specify only the next
  outcome so evidence can still change the route to the MVP.
- **Keep one shared record.** People, Bran and specialists need the same
  revision, not access to the same session. Use a known index and one current
  source per topic. Reconcile overlap with provenance so readers can tell
  approved constraints from observed behavior, stale claims and proposals.
  Keep prior decisions traceable. A plan is not permission to build.
- **Make the map independent of the skill.** A short [root `AGENTS.md`](../../AGENTS.md)
  points to the [project map](README.md) so a fresh session can find the
  same sources as a person. The map owns [navigation and contribution rules](README.md#how-to-contribute).
  Links let topics grow independently without duplicating policy per client
  or prescribing a directory tree. Other projects opt in explicitly and keep
  their own index. This is guidance, not access control.
- **Delegate expertise, not ownership.** Consult compatible specialists where
  they can change a material decision. Bran checks their evidence against
  the shared baseline, resolves differences with the user and verifies the
  integrated outcome. A completed call without an assessment is a gap.

## Evidence and limits

`git log --oneline -- skills/bran/SKILL.md` traces the portable skill
(`7809ab5`), [project adoption and continuity](../../skills/bran/references/project.md)
(`7632508`) and the [two-map first proposal](../../skills/bran/SKILL.md#new-system)
(`38715bb`). These commits establish the instructions, not model compliance.

In isolated Copilot CLI trials of the `38715bb` skill with delegation off, both
[new-system prompts](../../EVALS.md#1-starting-from-an-idea) produced the
two maps without edits. In the [finance follow-up](../../EVALS.md#finance-follow-up),
two entries survived a restart with a balance of 70.00. A fresh session
recovered the decision and evidence. The correction to 80.00 was planned,
not implemented. Repeat the cases with the intended revision before
generalizing to another host or model.

The [roadmap](roadmap.md) links later evidence and its limits. Host support
for file access, delegation, model selection and rendering varies. These are
cooperative instructions, not a scheduler or permission system.
