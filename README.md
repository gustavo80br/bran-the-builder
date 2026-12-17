# Bran the Builder

**Plan just enough. Build one working flow at a time.**

Bran is an [Agent Skill](https://agentskills.io/specification) for taking a
software idea or an unfamiliar codebase to its next working demo. Start with
`/bran` and describe what you want. No sequence of commands to learn, no
mandatory spec tree, no rewrite just because the project is old.

```text
/bran Our notes disappear on restart. Find out why and plan a fix. Don't edit yet.
```

For a CLI that keeps notes in memory, a useful plan might be:

> - **Now:** `add` and `list` share a process-local list.
> - **Next:** save one note, quit, then read it in a new process.
> - **Keep:** both commands and their output. **Defer:** accounts and sync.
> - **Proof:** use a disposable data directory and compare the text after restart.

That's a milestone. "Build the storage module" isn't.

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

## One entry point, different jobs

| Try this | What to expect |
| --- | --- |
| `/bran` | A quick look around and one useful question, or a single open decision in a non-interactive host. |
| `/bran Build a Python CLI that totals cents from stdin, one amount per line.` | A minimal working path and a check you can repeat. |
| `/bran Assess our checkout architecture. Where can we add pickup without changing delivery?` | Current boundaries, proposed change and trade-offs. No edits. |
| `/bran Prototype offline note capture. Find out whether a restart loses data.` | A bounded experiment, not a production platform. |
| `/bran Redesign the refund journey. Keep the existing API.` | Comparable directions before UI code. You choose. |
| `/bran Implement the approved note milestone and save a handoff.` | One integrated outcome, evidence and a next step. |
| `/bran Compare the roadmap with what's actually running.` | Drift and missing evidence, not an automatic rewrite of the plan. |

## Test the idea, not just the code

**Bran is an engineering partner, not an order taker.**

```text
/bran SKU lookup feels slow. Should we move from SQLite to PostgreSQL?
```

Suppose the project is a single-operator offline kiosk. Its lookup scans the
whole table. A useful answer isn't "Which database do you prefer?"

> **Keep SQLite for now.** Test an index on `sku` with representative data.
> It trades space and write overhead for cheaper lookups. If checkout already
> meets its latency goal, change nothing. PostgreSQL can help with concurrent
> writers, but adds a service and won't fix a missing index by itself. Revisit
> if measured contention, not lookup time, becomes the bottleneck.

For substantive proposals, Bran seeks **three independent reviews on distinct
models**, preferably from different families, when the host, permissions and
budget allow. Reviewers challenge the premise, cheaper alternatives and the
evidence for the working flow. Evidence beats a vote. Extra review needs a
specific unresolved risk. With fewer models Bran reports actual coverage;
with one context it labels a self-review. No extra command or model setup.

In autopilot, Bran can act on safe, reversible assumptions within the scope
you authorized. It states when to revisit them. A suggestion isn't a standing
rule, a review isn't permission to build, and visual approval still matters.

## Pick up in a fresh session

Bran follows the project's existing docs, including EGM specs. When a durable
handoff is wanted and none exists, the default index is `docs/sdd/README.md`.
It points to the architecture, roadmap, active milestone and, when relevant,
`DESIGN.md`. Small projects can keep these as sections of one file.

```text
/bran Resume from docs/sdd/README.md. What is proven, and what's left?
```

Use the actual index path if your project has a different one. The same prompt
works without the old chat: approved records describe the target, code and
checks show reality. A session task list can't overrule either. Bran doesn't
change your agent configuration to make this work.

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

After case 1, inspect the generated `total.py`, then run this from **that
disposable project's directory**, pointing to your clone of this repository:

```sh
python3 /path/to/bran-the-builder/tests/check_total.py
```

The [Python test](tests/check_total.py) runs the generated CLI on two inputs.
It makes no AI calls. A passing test proves the sums, not that the agent
followed the skill.

## License

[MIT](LICENSE)
