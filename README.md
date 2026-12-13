# Overlord 9000

One agent skill for setting a measurable stretch goal, implementing it and checking the result.

## Try it

**Proposal first** · Review the target, constraints and evidence before committing to the work.

```text
$overlord-9000 Make our video export faster without losing audio sync.
```

Reply “go ahead” to run the proposal. Overlord 9000 keeps the agreed target.

**Immediate execution** · Include “do it now” or “сразу делай” to skip the proposal pause.

```text
$overlord-9000 Сразу делай. Воспроизведи пропуск файла на тестовых данных,
исправь причину и проверь тот же сценарий до и после исправления.
```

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

See [usage and limits](skills/overlord-9000/SKILL.md). Review commands before running them. The CLI runs local commands with your permissions. Run the test suite with `python3 -m unittest discover -s tests`.

## Inspiration

- [Be Delusional · Attention Heads](https://github.com/DannyMac180/skills/tree/main/be-delusional) for raising the target while protecting existing behavior.
- [Megacooking · mameli](https://github.com/mameli/skills/tree/main/skills/megacooking) for combining implementation, stress testing and verification.
- [xqc-skills · mattppal](https://github.com/mattppal/xqc-skills) for reproducible checks.
- Lauren Tan’s posts on [ambitious prompts](https://x.com/poteto/status/2126754224843473374) and [testing with agents](https://x.com/poteto/status/2131783153215766591).
