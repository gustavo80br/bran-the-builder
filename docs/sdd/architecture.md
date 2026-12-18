# Bran architecture and decisions

[Engineering map](README.md)

## How a request works

The installable unit is [the skill directory](../../skills/bran). The host
discovers its metadata and loads the instructions when the skill is activated.
There is no Bran service, background process or private project database.

1. The host supplies the request, available tools and permissions. The model
   interprets the request against the target project's code and guides.
2. The skill guides the response. A broad new idea gets a proposed design
   and ordered outcomes. In an existing system, the model traces the relevant
   flow or resumes from accepted records. A narrow request stays narrow.
3. The host can run authorized changes and checks. Confirmed decisions and
   evidence belong in the **target project's** own sources. This repository's
   `docs/sdd/` describes how to develop Bran, not what to copy into that project.

## Accepted decisions

- **One entry point.** Keep `/bran` usable without a sequence of commands
  or a particular host's orchestration features.
- **Recommend before asking.** Challenge the proposed solution against the
  goal. Prefer reuse and reversible assumptions (KISS); ask about choices
  that change the next action rather than interviewing for a complete spec.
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
(`7809ab5`), [project adoption and continuity](../../skills/bran/SKILL.md#read-the-project-not-the-last-conversation)
(`7632508`) and the [two-map first proposal](../../skills/bran/SKILL.md#first-proposal-for-a-new-system)
(`38715bb`). These commits establish the instructions, not model compliance.

In isolated Copilot CLI trials of the `38715bb` skill with delegation off, both
[new-system prompts](../../EVALS.md#1-starting-from-an-idea) produced the
two maps without edits. In the [finance follow-up](../../EVALS.md#finance-follow-up),
two entries survived a restart with a balance of 70.00. A fresh session
recovered the decision and evidence. The correction to 80.00 was planned,
not implemented. Repeat the cases with the intended revision before
generalizing to another host or model.

The map separates the [independent-reader check](README.md#shared-project-context)
from the [project entry pilot](README.md#entry-without-bran).
The host controls activation, access to tools and model selection. The
[review instructions](../../skills/bran/SKILL.md#challenge-material-proposals-once)
seek three distinct models when permitted; one context means self-review.
These trials did not establish independent multi-model review, image generation
or live container execution. Pausing for agreement before replanning a
disputed direction is a draft, not part of this baseline.

## Open decision

Would loading guides on demand or using dedicated review agents improve
on the current single skill? One file avoids a second lookup but loads every
topic. References could reduce context at the risk of missing guidance.
Specialists could improve focus but depend on host support and compatible
inputs. These are hypotheses, not approved changes.

For example, a host might select a reviewer that expects documents from
another workflow. The call can finish without assessing the proposal.
Compare the same proposal and evidence under each option: did the reviewer
address the actual decision, give a reason grounded in the evidence and
identify meaningful risks or explain why none were found? Check missing
inputs, cost and latency too. Count useful assessments, not completed calls;
report distinct models only when their identities are known. No restructuring
has been approved.
