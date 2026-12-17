# Bran the Builder

**Start with an idea. Keep the architecture clear as the project grows.**

Bran is an [Agent Skill](https://agentskills.io/specification) for
**evolutionary spec-driven development (SDD)**. Describe what someone should
be able to do. You don't need a stack or a complete requirements document to
get a concrete proposal.

The first spec can be a few sentences: what should work, which boundaries
matter and how to tell. Accepted decisions guide the code. Tests and feedback
show where the design needs to evolve. Bran keeps that reasoning in the
project so the next session can build on it.

## From a rough idea to a project decision

**Start in an empty project.** No code, guides or technology choices yet.

```text
/bran I'm thinking of an app to jot down notes on the train and find them later, even without a signal.
```

Instead of asking you to pick a database, Bran might say:

> I'd start with one person on one device. The notes module takes text and
> lists recent notes. It passes reads and writes to a local store. I'd use
> SQLite there: it works offline, and the rest of the app doesn't need to
> know how notes are stored.
>
> Try one thing first: go offline, save "Platform 6", close the app and
> reopen it. The same text should be there. Leave accounts and sync for
> later, unless you need to read the note on a second device.

That's a proposal. Nothing has been written or made a project rule.

**Accept the part you want to keep.**

```text
/bran I like that split. Use SQLite, build the offline flow without a UI for now and record the decision.
```

In a Python implementation, `notes.py` could expose `add(text)` and
`list_notes()`, with only `local_store.py` touching SQLite. Bran checks the
restart behavior and the boundary, then records the decision, why it matters
and what the check showed in the project guides.

**Next session, no chat history.**

```text
/bran I'm adding an importer. Could it just insert rows straight into SQLite? Review only.
```

**Bran is an engineering partner, not an order taker.** The project index
leads back to the storage decision and restart evidence. Direct inserts
would bypass the public API, so Bran recommends `add(text)` instead. The
review changes no files.

## Already have a working system?

```text
/bran Map how notes are saved and organize the existing guides. Documentation only.
```

On first adoption, Bran traces the flow through the code, tests and scattered
docs. Suppose the README promises durable notes, but `add` writes to a list
in memory and the only test reads it back in the same process. Bran records
that gap and links the existing sources. It doesn't refactor the app or turn
today's behavior into an approved rule.

From there the cycle is the same: specify just the next result, check it
against the agreed boundaries and update the relevant guide with evidence.
The goal determines whether to preserve the architecture or propose a change.

## Install in a project

From the Git repository where you want to use Bran, with a recent
[GitHub CLI](https://cli.github.com/manual/gh_skill_install):

```sh
gh skill install gustavo80br/bran-the-builder bran --agent github-copilot --scope project
```

Start [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
in that project, or run `/skills reload` in an open session. Check with
`/skills get bran`, then try `/bran`.

**Manual install:** copy the [bran folder](skills/bran) to
`.github/skills/bran/` in your project. Other Agent Skills hosts can load the
same [SKILL.md](skills/bran/SKILL.md) from their own skills directory. If a
host doesn't support slash commands, ask it to use the `bran` skill by name.

## Where the project keeps its memory

Use `/bran` on its own to find the current work. In an empty project it asks
what someone should be able to do first. If you already have a project, Bran
reads the relevant guides before proposing changes and checks the result
against them. It updates affected records in place when authorized.

Bran reuses the project's index and existing guides, including EGM specs.
The default index is `docs/sdd/README.md`. It's a map, not another copy of
the docs.

| To find out... | Follow the index to... |
| --- | --- |
| Who owns a behavior and which dependencies are allowed? | Architecture and module guides |
| Why was an approach chosen, and when should it change? | Accepted decisions |
| What's active, what's proven and what's next? | Roadmap and current milestone |
| Which visual rules apply? | `DESIGN.md` or the existing design guide |

These can be sections of one file. A project without guides can start from
its existing code and tests. Bran doesn't create a parallel documentation
tree or rewrite a guide when its facts haven't changed.

**Installing a skill doesn't make it an always-on hook.** Invoke `/bran`
when you want this workflow. To point other sessions to the same guides,
you can add this to existing repository instructions, such as
`.github/copilot-instructions.md` for Copilot. Adapt the path to your project:

> Before changing code, read `docs/sdd/README.md` and the guides it links for
> this area. Follow approved boundaries, flag conflicts and check the result
> against them. When authorized, update affected guides in place.

This gives sessions that read those instructions a starting point even
without `/bran`. It doesn't force skill activation or enforce compliance.
Bran doesn't edit your instructions automatically.

## When the architecture should change

An existing rule can be wrong. Bran flags conflicts instead of quietly
rewriting the guide to match the code. It recommends the smallest change
that addresses the problem, explains the trade-off and waits for approval
before replacing an accepted decision.

For example, slow SKU lookup at a single-operator offline kiosk might call
for testing a SQLite index, not migrating to PostgreSQL. An index costs
space and write time. A new service adds operational work and won't fix a
missing index by itself. Measured contention between writers would be a
reason to reconsider.

For substantive proposals, Bran seeks **three independent reviews on distinct
models**, preferably from different families, when the host, permissions and
budget allow. Reviewers challenge the premise, cheaper alternatives and the
evidence for the working flow. Evidence beats a vote. Extra review needs a
specific unresolved risk. With fewer models Bran reports actual coverage;
with one context it labels a self-review. No extra command or model setup.

In autopilot, Bran can act on safe, reversible assumptions within the scope
you authorized. It states when to revisit them. A suggestion isn't a standing
rule, a review isn't permission to build, and visual approval still matters.

## What depends on your tools

- **Design:** your chosen specialist comes first, then the project's choice.
  Otherwise Bran suggests Impeccable. The default is three image cards of the
  same scenario, informed by the existing identity. If the specialist or image
  tools are unavailable, Bran asks before using an alternative. It still waits
  for your choice and needs a renderer to verify the result.
- **Validation:** native checks first. When a real service matters, Bran can
  plan for Docker/Compose or native [WSL containers](https://learn.microsoft.com/en-us/windows/wsl/wsl-container)
  (`wslc`), not assume the two are interchangeable. Missing checks stay visible.

Bran is Markdown, not a runtime or a permission system. It bundles no image
generator, container engine or background memory. Results depend on the host,
model, available tools and granted access.

## Test Bran

Run the [five manual scenarios](EVALS.md) in disposable projects. Check that
the agent actually loaded Bran and compare its actions with the pass and fail
criteria, not a reference transcript.

For the separate CLI check in case 1, inspect the generated `total.py`, then
run this from **that disposable project's directory**, pointing to your clone:

```sh
python3 /path/to/bran-the-builder/tests/check_total.py
```

The [Python test](tests/check_total.py) runs the generated CLI on two inputs.
It makes no AI calls. A passing test proves the sums, not that the agent
followed the skill.

## License

[MIT](LICENSE)
