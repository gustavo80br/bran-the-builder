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

## One idea, two maps

```text
/bran I want to build a personal finance app.
```

For a broad idea like this, Bran's first reply should propose **both maps**
and a way to test the first milestone. No extra prompt or stack selection
needed. An idea alone doesn't authorize edits. This example illustrates the
workflow across sessions, not a transcript or a fixed template.

### Architecture: what belongs where?

Assume one person enters transactions manually on one device. Start with a
single app and SQLite: it works offline and needs no database server. Revisit
that choice if several devices need to share a ledger.

```mermaid
flowchart LR
    Client[Input and summary] -->|Income or expense| Ledger[Ledger]
    Ledger -->|Validated entry| Store[(SQLite)]
    Store -->|Saved entries| Ledger
    Ledger -->|Balance and history| Client
```

The client displays the balance but never calculates it. On a phone, keep
quick entry and the updated balance together. The ledger validates amounts
and works in integer cents to avoid rounding errors. SQLite stores entries,
not a second balance that can drift out of sync.

### Roadmap: what can someone actually do?

| Proposed order | Observable outcome |
| --- | --- |
| 1. Proof of concept | Record income and an expense in a terminal. Reopen the app and see the same balance. |
| 2. First mobile flow | Record a purchase on a phone and see the updated balance immediately. |
| 3. Minimum viable product (MVP) | Review this month's spending by category and open the entries behind each total. |

These aren't mandatory stages. A milestone can span several modules:
even the first one uses all three.

### Specify, build and check the next milestone

The first spec can be this small:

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

With your approval, Bran moves corrections up the roadmap. The next spec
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

## Install for Copilot

With a recent [GitHub CLI](https://cli.github.com/manual/gh_skill_install),
choose one scope. **Personal** makes Bran available across your projects:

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
`.github/skills/bran/` in your project. Other Agent Skills hosts can load the
same [SKILL.md](skills/bran/SKILL.md) from their own skills directory. If a
host doesn't support slash commands, ask it to use the `bran` skill by name.

## Where the project keeps its memory

Use `/bran` alone to find the current work. In an empty project without
a goal, Bran asks what someone should be able to do first. A narrow request
stays narrow: it doesn't trigger a new project roadmap.

Bran follows the existing project index and guides, including EGM specs.
If a new index is needed, the default is `docs/sdd/README.md`. It points to
architecture and accepted decisions, the roadmap, the active milestone with
its checks and next action, and `DESIGN.md` where relevant. A small project
can use sections of one file. With permission, Bran updates affected sources
in place rather than building a parallel documentation tree.

Working on Bran itself? Start with the [engineering map](docs/sdd/README.md).

**Installation isn't an always-on hook.** To help sessions find the guides
even without `/bran`, you can add this pointer to existing instructions such
as `.github/copilot-instructions.md`. Adapt the path to your project:

> Before changing code, read `docs/sdd/README.md` and the guides it links for
> this area. Follow approved boundaries, flag conflicts and check the result
> against them. When authorized, update affected guides in place.

Bran doesn't change your instructions automatically. A pointer doesn't force
activation or enforce compliance.

## What powers the workflow?

`/bran` is one Markdown skill, not a chain of internal skills. It uses
what the task needs and the host permits. In autopilot it can make
reversible choices within scope, not override accepted decisions.

- **Review:** for substantive proposals, Bran seeks three independent reviews
  on distinct models if the host, permissions and budget allow. It weighs
  evidence, not votes, and labels a single-context assessment as self-review.
- **UI:** an external design specialist is optional. Your choice takes priority
  over the project's preference. If neither is set, Bran suggests Impeccable.
  The default is three comparable image previews before implementation. If
  tools are missing, Bran asks before switching to an alternative and still
  waits for your selection.
- **Validation:** native checks first. If a service matters, Bran can plan for
  Docker/Compose or native [WSL containers](https://learn.microsoft.com/en-us/windows/wsl/wsl-container)
  (`wslc`). Neither runtime is bundled. Checks that couldn't run stay unverified.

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
