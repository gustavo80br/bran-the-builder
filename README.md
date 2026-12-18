# Bran the Builder

**Map the architecture. Specify one milestone at a time.**

Bran is an **evolutionary spec-driven development (SDD) workflow** packaged
as one [Agent Skill](https://agentskills.io/specification). Start with
`/bran` and a goal. Bran recommends a design you can revise instead of
asking you to settle every technical choice up front.

The **architecture** maps responsibilities and data flow. The **roadmap**
orders outcomes people can try. Specify only the next milestone, build it
when authorized, then use the evidence to decide what comes next.

[Install for Copilot](#install-for-copilot) | [Read the skill](skills/bran/SKILL.md)

## From a rough idea to a working finance app

```text
/bran I want to build a personal finance app.
```

Bran helps you turn that idea into a question the app can answer. Maybe
it's **"How much do I have left after a purchase?"** If you're more interested
in where your money goes, you could start with spending by category.

Say the balance matters most. Bran sketches an architecture and a roadmap
you can adjust. Together you pick one thing to try and decide how to tell
if it works. Bran builds it when you ask. What you learn along the way
shapes each new milestone toward the MVP.

```mermaid
flowchart TD
    Goal(["How much do I have left?"]) --> Design["Proposed architecture"]
    Goal --> Plan["Roadmap to the MVP"]
    Design --> Choose["Choose one flow together"]
    Plan --> Choose
    Choose -->|At your request| Build["Bran builds that flow"]
    Build --> Check["Verify balance on restart"]
    Check -->|I mistyped an expense| Revise["Corrections before mobile"]
    Revise -->|Revise the roadmap| Choose
```

### A starting architecture

For one person on one device, Bran could suggest a single app with SQLite.
It works offline without a database server. If several devices need to
share a ledger, that's a reason to revisit the choice.

The client collects entries and displays the balance. The ledger validates
each amount and calculates the balance in integer cents to avoid rounding
errors. SQLite stores the entries, not a separate total that could drift
out of sync.

### A roadmap you can change

| Proposed order | Observable outcome |
| --- | --- |
| 1. Proof of concept | Record income and an expense in a terminal. Reopen the app and see the same balance. |
| 2. First mobile flow | Record a purchase on a phone and see the updated balance immediately. |
| 3. Minimum viable product (MVP) | Review this month's spending by category and open the entries behind each total. |

### Make the first milestone testable

The terminal flow already exercises the client, ledger and storage together.
You can try it before deciding how the mobile screen should look:

> Start with an empty ledger. Record income of 100.00 and an expense of 30.00.
> Close and reopen the app. Expect **two entries and a balance of 70.00**.
> Reject a zero amount without changing either. Leave bank imports and the
> mobile interface out of this milestone.

```text
/bran Build only the terminal flow. Test it and record the design and results.
```

Now Bran can implement the flow. It checks that only the ledger calculates
the balance, records why in the architecture guide and saves the actual
restart result with the milestone. If the balance looks right before closing
but the entries disappear on restart, the milestone stays open.

### Let real use change the plan

Suppose the restart check passes, but trying the app exposes a problem.
In a fresh session:

```text
/bran I entered 30 instead of 20. Can I just edit the balance? Review only.
```

**Bran is an engineering partner, not an order taker.** Reading the guide,
Bran finds that the ledger derives the balance from entries. Editing the
total would make it disagree with the history. Bran can recommend moving
corrections ahead of mobile entry without editing files during the review.

If you ask Bran to update the roadmap, it moves corrections up. The next spec
is now simple: correct the expense to 20.00, reopen the app and see
**80.00** with the same two entries. The ledger rule still holds.

## Already have a working system?

```text
/bran Map the balance calculation and organize the guides. Docs only.
```

On first adoption, Bran traces the relevant flow through code, tests and
scattered docs. If an importer writes its own balance despite the ledger
rule, Bran flags the conflict and links the evidence. It doesn't refactor
the importer or turn the shortcut into policy. The goal determines whether
to preserve the boundary or propose a change for approval.

### Replanning isn't resuming

```text
/bran The totals still disagree. Replan the project and organize the docs.
I need to keep my entries and the import format.
```

If the direction is in doubt, Bran pauses **before proposing milestones**.
Instead of assuming the current stack is right or blaming it, Bran might say:

> Keep the entries and import format intact. The importer and ledger each
> calculate totals. That could explain the mismatch, but we haven't compared
> them on the same data. I'd keep SQLite and check those paths before risking
> a migration. Does that fit what you need to stabilize?

Correcting a fact doesn't approve a direction. Organizing docs can clarify
facts and links without changing the plan. Once you agree on the direction,
Bran can propose milestones; saving them and building still depend on what
you authorize. Resuming an accepted plan or reprioritizing one item doesn't
require another round of alignment.

## Install for Copilot

Use a recent [GitHub CLI](https://cli.github.com/manual/gh_skill_install).
Choose **one** source and scope. To try the version in a local checkout,
run this from that checkout with a fresh destination:

```sh
work=$(mktemp -d) &&
git init -q "$work" &&
gh skill install . bran --from-local --dir "$work/.agents/skills" &&
cd "$work"
```

The commands below fetch the **published** version, not unpublished local
commits. **Personal** makes Bran available across your projects:

```sh
gh skill install gustavo80br/bran-the-builder bran --agent github-copilot --scope user
```

**Project only:** run this in the Git repository where you want to use Bran:

```sh
gh skill install gustavo80br/bran-the-builder bran --agent github-copilot --scope project
```

Start [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
in your project, or run `/skills reload` in an open session. Use
`/skills get bran` to check which copy is loaded, especially if you already
have a project copy.

**Manual install:** copy the [bran folder](skills/bran) to
`.github/skills/bran/` in your project. Include `references/`, not just
`SKILL.md`. Other Agent Skills hosts can use the same folder. If a host
doesn't support slash commands, ask it to use the `bran` skill by name.

## Where the project keeps its memory

Use `/bran` alone to find the current work. In an empty project without
a goal, Bran asks what someone should be able to do first. A narrow request
stays narrow: it doesn't trigger a new project roadmap.

Start at the project's existing index, or `docs/sdd/README.md` by default.
It points to one current source per topic: product goals, design, architecture,
decisions, roadmap and evidence for the active milestone. Keep the guides you
already use, including EGM specs. `PRODUCT.md` and `DESIGN.md` are possible
names, not required files.

**The convention is how to find things, not how many folders to create.**
A topic can be a section, a guide or a small index with relative links to
more detail. As topics grow or new ones appear, keep the path from the
project index working. No duplicate guides or instructions at every level.

### Share the guides without running `/bran`

When organizing documentation, Bran can offer to link your index from the
project's root `AGENTS.md`. To opt in, ask:

```text
/bran Add a short pointer to our current project index in AGENTS.md.
Keep the existing instructions.
```

Anyone can follow the link without installing Bran. See this project's
[root instructions](AGENTS.md) and [engineering map](docs/sdd/README.md).
Specialists read and propose by default. If a tool expects a different
filename, point it to the current source instead of creating a competing
copy. Organizing docs doesn't authorize changing instructions or settings,
committing or publishing.

[Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
and [Codex](https://developers.openai.com/codex/guides/agents-md) support
`AGENTS.md`. If `CLAUDE.md` takes precedence in
[Claude Code](https://code.claude.com/docs/en/memory#agents-md), it can
import a neighboring `AGENTS.md` with `@AGENTS.md`.
[Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) can use `@./AGENTS.md`
in `GEMINI.md` or include `AGENTS.md` in `context.fileName`. Check discovery
in a fresh session. This is guidance, not enforcement: clients and skills
may not load the file or follow its links.

## What powers the workflow?

`/bran` is one Markdown skill. Its core handles scope, permissions and when
to stop. It reads [focused guides](skills/bran/references) as needed. If a
required guide is missing, Bran reports the gap rather than improvising.
Autopilot can make reversible choices within scope, not supply missing consent.

- **Review:** for material decisions, Bran seeks three independent assessments
  on distinct models when the host, permissions and budget allow. It checks
  compatibility, compares evidence and owns integration. A finished call
  isn't a review. A single-context assessment is labeled self-review.
- **UI:** ask for a screen and Bran goes straight to three comparable images,
  then waits for your choice. A local browser can capture isolated prototypes.
  Your preferred specialist comes first; an optional one isn't a blocker.
  Without a required specialist or a way to show images, Bran explains the
  blocker and stops. Text isn't a visual preview.
- **Validation:** native checks first. If a service matters, Bran can plan for
  Docker/Compose or native [WSL containers](https://learn.microsoft.com/en-us/windows/wsl/wsl-container)
  (`wslc`). Neither runtime is bundled. Checks that couldn't run stay unverified.

## Test Bran

Try the [end-to-end exercise](EVALS.md#one-app-across-sessions) or individual
[behavioral checks](EVALS.md) in disposable projects. Check what the agent
actually loaded, did and demonstrated, not whether it matched a transcript.
See [Bran's product roadmap](docs/sdd/roadmap.md) for recorded results and limits.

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
