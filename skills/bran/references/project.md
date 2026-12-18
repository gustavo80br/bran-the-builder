# Project records

The project owns its memory. Keep what guides decisions and delivery in its
versioned files, never in the installation, private session state or a chat
transcript. Respect the project's explicitly adopted index or the one the
user names; otherwise use `docs/sdd/README.md` relative to the project root.

## Adopt without starting over

Trace one relevant flow from entry to observable result through code, tests,
working changes and scattered guides. Reconstruct who does what, exchanges
and dependencies. Separate evidence, approved intent, hypotheses, drafts and
obsolete claims. Note contradictions and what's not verified. Don't require a
full inventory, a rewrite or a particular stack.

If direction is disputed, leave roadmap and milestone files untouched, even
to label them disputed. Follow the alignment stop in the core.

When authorized to organize, **consolidate, don't just catalog**. Extract goals,
constraints, decisions and reasons with their origin. Reconcile overlaps in
one current source per topic. Reuse sound guides in place, including EGM
specs. Treat raw notes, historical records and drafts as read-only evidence
unless the user explicitly names them for editing. Put clarifications in the
current guide, not back in those originals. Link superseding decisions.
Don't move or delete sources without permission. Where evidence doesn't
settle a conflict, link both accounts and leave the decision open.

Use the map to answer these questions. Names and depth are flexible.

| Source or section | What belongs there |
| --- | --- |
| Product brief, e.g. `PRODUCT.md` | Audience, problem, goals and non-goals |
| Architecture and module guides | Responsibilities, boundaries, exchanges and contracts |
| Accepted decisions | Choice, rationale, scope, trade-offs and when to revisit |
| Roadmap | Ordered usable outcomes, dependencies and current status |
| Active milestone | Scope, acceptance, how to try it, expected vs observed, limits and next action |
| Visual guide, e.g. `DESIGN.md` | Approved identity, tokens, components and references |

Keep the route stable, not the layout. A topic can start as a section, grow
into a guide or link through a topic index. Check the relative links all the
way to the current source for new and split topics. No empty scaffolding,
parallel specs or extra instruction files per branch. Link the index from
the project README when in scope.

## Make it usable without Bran

Put the contribution rule in the map: read first. For a missing or conflicting
source, cite the paths, explain the impact and propose a fix without writing.
Edit only the current source within authorized scope. Tell other readers that
a tool's filename requirement is not permission to create a file, even a
link-only stub. Offer a source link or scoped excerpt with its revision.
Propose adaptation if necessary; don't bootstrap, create a mirror or replace
the project's identity with tool defaults.

During adoption or organization, if the root `AGENTS.md` lacks a pointer,
offer one briefly. Don't delay other work or repeat the offer on routine
tasks. **Documentation permission is not instruction permission.** Before an
explicitly authorized pointer edit, compare existing instructions, the README
and actual destinations. If indexes conflict or a destination is missing,
explain the impact and stop that edit until resolved. Preserve unrelated rules.
Leave an equivalent pointer alone. Otherwise link the actual index once with
a verified relative path. Direct readers to follow it to the relevant sources
at this revision before advising or editing. Include a short write boundary:
questions and tool defaults don't authorize creating or editing guides.
No `/bran` invocation required.

## Resume and hand off

Check the active link against the accepted roadmap and evidence. For a stale
pointer use the single clearly active unfinished outcome. If none is active,
propose the first unblocked approved outcome, if any. If several compete,
resolve from the request or ask one focused question. A session plan is a
work list, not authority. Don't resume a disputed plan as if still accepted.

For an authorized handoff, update only materially affected sources in place,
including status and the active pointer. Preserve confirmed decisions and
reasons. Link the check, evidence, revision, blocker or next action. Ask if
a newcomer can find the controlling decision **and why it matters**, what
they can try, what remains unverified and what's next. Explain those points
when briefing them. If writes are out of scope, report the gap and location.
