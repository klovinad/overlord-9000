# Overlord 9000

Start with a small request. Overlord 9000 challenges the obvious fix, proposes a target that forces a different approach, then implements and tests it when you give the go-ahead.

Ask for a faster export and it might target a cut from 20 minutes to 2 on the same timeline. It could investigate reusing unchanged segments while preserving frame count, quality and sync. If encoding alone takes 4 minutes, it has to measure that cost and check whether it can be avoided. These numbers illustrate the method.

For other tasks it can aim to remove half the steps, cover every case in a defined inventory, or prove an invariant or find a counterexample.

## Try it

**Proposal first** · Review the target, constraints and evidence before committing to the work.

```text
$overlord-9000 Make our video export faster without losing audio sync.
```

Approve the proposal in your own words. Even a short reply can be enough when the next action is clear.

**Immediate execution** · Ask to proceed in the initial request to skip the pause. The same ambition and verification steps still apply.

```text
$overlord-9000 Сразу делай. Воспроизведи пропуск файла на тестовых данных,
исправь причину и проверь тот же сценарий до и после исправления.
```

## Playtesting

“Sometimes my jump doesn’t register” can mean pressing just before landing or just after leaving a ledge. Overlord tests the two timings separately. For balance problems it compares normal play with repeated shortcuts under matching conditions. The [playtesting guide](skills/overlord-9000/references/playtesting.md) covers controls, navigation, sound, difficulty and rewards.

## Time and quality

Tell Overlord how much time you have in your own words.

| Request | How the work changes |
| --- | --- |
| “I need a fix in two minutes.” | Prioritize the smallest safe change and a decisive check. Flag anything still unverified. |
| “You’ve got about 20 minutes.” | Get a working version early, then compare options and test likely failures. |
| “Take your time and polish it.” | Explore alternatives, stress the result and review the final output again. |
| “Make the export take two minutes.” | Treat two minutes as the export target. Choose effort based on the task. |

The agent plans around the available time. Exact delivery times depend on the environment. For stress runs, `--budget 60` gives the whole batch a 60-second allowance while `--timeout 10` limits each individual command to ten seconds. An incomplete run exits unsuccessfully and lists unstarted seeds in the JSON report. Allow extra time for process startup, cleanup and reporting.

## Install in Codex

```sh
npx skills add klovinad/overlord-9000 --skill overlord-9000 -a codex
```

Or copy [skills/overlord-9000](skills/overlord-9000) to `~/.codex/skills/overlord-9000` and start a new session. The optional checks use Python 3.10+ and Git. No other skills are required.

## Checks

| Command | What it checks |
| --- | --- |
| plan | Whether parallel workers declare overlapping paths |
| stress | Which deterministic inputs fail and whether they fail again |
| red / green | Whether the same test fails for the expected reason and passes after a change |
| record / verify | Whether the observed command succeeded and the Git inputs still match |

See [20 behavioral scenarios](tests/scenarios.md) and [usage and limits](skills/overlord-9000/SKILL.md). Review commands before running them. The CLI runs local commands with your permissions. Run the test suite with `python3 -m unittest discover -s tests`.

## Inspiration

- [Be Delusional · Attention Heads](https://github.com/DannyMac180/skills/tree/main/be-delusional) for raising the target while protecting existing behavior.
- [Megacooking · mameli](https://github.com/mameli/skills/tree/main/skills/megacooking) for combining implementation, stress testing and verification.
- [xqc-skills · mattppal](https://github.com/mattppal/xqc-skills) for reproducible checks.
- Lauren Tan’s posts on [ambitious prompts](https://x.com/poteto/status/2126754224843473374) and [testing with agents](https://x.com/poteto/status/2131783153215766591).
