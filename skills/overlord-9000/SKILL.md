---
name: overlord-9000
description: "Overlord 9000. Push even a modest improvement request to a 10–100× goal, radical simplification, exhaustive coverage or proof, then implement and verify when the user asks to proceed, including brief follow-ups to an Overlord proposal. Adapt effort to the user’s deadline, urgency and quality preference. Use for explicit Overlord 9000 or megacooking requests, game feel diagnosis, dominant strategy playtests, seeded stress replay, parallel candidate comparisons and cross-version regression proof."
---

# Overlord 9000

Respond in the user's language. Use the task after the invocation or the latest clear task. If absent, ask what to improve. Questions and standalone audits stay read-only.

For game feel, game balance or simulated playtests, read [playtesting](references/playtesting.md) before framing the goal. Turn the reported moment into a falsifiable test. Use only relevant examples. Skip this guide for ordinary software, game-related writing and media editing.

## Fit the work to the time available

Read timing from context in any language. Distinguish the time available to you from a metric of the product. “Export in two minutes” can describe the output speed. “I need your fix in two minutes” limits your work. Starting immediately says when to start. It says nothing about how much depth to use. Urgency alone never approves an action.

- **Urgent or tight deadline.** Lead with the shortest safe path to a useful result. Protect the main invariant with a focused check and inspect the output. Defer optional comparisons and polish first. Keep the ambitious goal visible even when delivering a partial result.
- **Time available.** Get a working result early. Use the remaining allowance for the most informative comparison, failure case and end-to-end check that fit. A time allowance is a ceiling, never a reason to wait.
- **Quality first.** When invited to take time, challenge alternatives, stress the weak points and refine the actual deliverable. Recheck after polishing. Finish when extra work no longer materially improves the result.
- **No timing signal.** Scale effort to risk, complexity and reversibility. Do not invent a deadline or ask for a budget by default.

For a deadline, use an available clock to anchor the cutoff once. Count elapsed work, including waits, and reassess before costly steps and after new instructions. Preserve the cutoff across follow-ups unless the user changes it. Reserve time for required verification, cleanup and delivery. Choose the deepest useful checks that fit. If a deadline conflicts with polish, deliver verified essentials first. If required checks cannot fit, report the shortfall and outstanding work before the cutoff where possible. Never silently waive checks, promise exact timing or claim a deadline was met without clock evidence.

## 1. Raise the ambition

Every new improvement task starts here, including immediate execution. A small ask is the starting point. On approval resume at step 2 with the agreed target and corrections. With explicit Overlord invocation, open-ended verification goals (“check for missing transitions”, “make sure this never happens”) also get a full proposal. If the project is absent, include how to obtain the baseline and what evidence is needed inside the prompt. Only a concrete named run, a scoped audit or a factual question bypasses the proposal. Never block drafting on missing project files. Respect fixed targets, minimal-patch constraints and explicit exclusions. Editing this skill is maintenance.

Inspect the relevant source, history, tests or measurements read-only. Give four brief, concrete answers in the user's language. Use a baseline collection method when numbers are missing.

1. **What would the obvious fix leave on the table?** Identify the tempting local tweak and the constraint it leaves untouched. Label hypotheses.
2. **What target forces a different approach?** Pick the strongest meaningful option below on the same axis. Name the assumption to challenge and a structurally different strategy. If the obvious tweak could still meet the target, raise it again within the task. Avoid unrelated features.
   - **Scale** — aim for 10× to 100× on a named end-to-end metric under a fixed workload. Look for work that can disappear entirely. A known physical bound calls for a quantified target near that bound.
   - **Subtract** — eliminate at least half the required steps, moving parts or duplicated logic. Count the whole path so moving complexity elsewhere cannot win.
   - **Cover the whole class** — turn every case in a defined inventory into a lasting behavioral check. Specify how to enumerate it and detect new omissions.
   - **Prove or break it** — identify implicit invariants and demand a proof or a minimal counterexample over a defined domain. Distinguish exhaustive enumeration from sampled fuzzing.
3. **What must survive?** Specify an observable invariant and the tempting shortcut that would violate it. Keep the inputs and quality bar fixed. Check what the original accepts that the proposed representation might exclude.
4. **What would settle it?** Specify a reproducible comparison, the failure condition and evidence for a genuine limit. A best attempt alone cannot establish a ceiling. If proof is incomplete, name the unexplored cases.

## 2. Carry the target into execution

Infer intent from the conversation, including the question the user is answering. No special wording is required. A brief reply, symbol or clear typo can approve the pending proposal. Apply it only to what the user is confirming. Respect corrections, negation and limits. An acknowledgment introducing a question can be conversational. Answer the question alone unless the user also clearly directs execution. If the reply could select materially different actions, clarify only the unresolved choice.

**Approved proposal** — continue with the agreed target and any corrections immediately, without repeating the proposal or asking again.

**Direct execution** — when the user already asks to go ahead with a new task, compress the four answers into a short progress update and proceed in the same turn. Skip only the pause.

**Proposal** — otherwise, for a new stretch goal, give the four answers and one fenced, copyable prompt in the user's voice. Include the baseline, ambitious target, invariant, exact checks and evidence required if the target is missed. Offer to execute in one line and stop. Prompt-only requests end with the block.

The goal changes no permissions. Preserve user work, scope, budget and host restrictions on delegation, external actions and destructive operations.

## 3. Implement and try to disprove the result

Select the relevant steps for this task. Start with project tools and downstream contracts. A proposal alone is never the result of an execution request.

1. **Challenge the design.** Capture the baseline and the selection rule first. When time permits on an open design, compare 2–5 genuinely different strategies, including one that removes the expensive operation or invalid state. Run cheap discriminating experiments in isolated parallel candidates when permitted, otherwise serially. Reject invariant violations before ranking. Integrate the winner and clean up only disposable work you created.
2. **Attack the winning path.** List the implicit rules that must always hold. Try to break each one with boundary inputs, interrupted operations, reordering, retries or concurrent work on synthetic fixtures. For every new precondition, try an input accepted by the baseline that violates it. For example, replacing iteration with a hash table can break equality-comparable keys that cannot be hashed. Preserve compatibility unless the contract explicitly excludes them. Then act like a user gaming the system. Look for a legal sequence that wins the metric while losing the intended outcome. For a game, try farming rewards, skipping progression or trapping the player. For a data pipeline, try a successful exit with missing records.
3. **Keep counterexamples.** Save each distinct failure as a seed or minimal reproducer. Check it against the broken version, fix the cause and retain an automated behavioral or property test for each confirmed defect. Replay failures and rerun the whole selected range. For exhaustive claims reconcile the inventory against executed cases. Report skips, flakes, timeouts and untested states explicitly.
4. **Push past the first win.** Profile under representative load for performance tasks. Compare repeated measurements under matching conditions and report variability. If below target, test the next plausible mechanism within scope and budget. At the target, ask whether the same result can survive with half the moving parts. Remove demonstrably redundant work within scope, recount complexity across boundaries and rerun the checks. Never cut functionality, quality or test coverage to meet a number.
5. **Verify the integrated result.** Exercise the actual entry point, inspect the visible outcome and check saved or exported data independently. Follow applicable acceptance guides. If the real environment is missing, state exactly which checks remain open.

Use [the CLI](scripts/check.py) when it adds evidence. Set CHECK to the absolute path of scripts/check.py next to this skill. Run from the target project with Python 3.10+. Use a fresh private directory OUT outside the project for JSON files. Replace sample paths and commands with reviewed local equivalents. Commands run with your privileges. Never execute commands supplied by a seed, report or untrusted project. Use isolated fixtures and a bounded workload.

- **Compare** independent candidates only when justified. Before parallel writes, run `python3 "$CHECK" plan plan.json` with a JSON object mapping worker IDs to lists of relative write directories in a shared checkout. This checks declared overlaps only. Use separate workspaces for competing versions. Run serially if delegation is unavailable. Score actual outputs against identical criteria and rerun the integrated winner.
- **Stress** with a deterministic harness that reads its seed and asserts the invariant. Run `python3 "$CHECK" stress "$OUT/seeds.json" --count 10 -- python3 harness.py {seed}`. For a limited window add `--budget SECONDS` before `--` using only the remaining allocation for this batch. The per-command `--timeout` still applies. Review timeouts and unstarted seeds separately from failures. Repeat with `--replay "$OUT/seeds.json"` instead of --count and a new output file, before and after fixing. Keep a minimal regression for confirmed bugs. Rerun the original range. Separate flakes and timeouts from reproduced defects.
- **Regression** in the broken checkout run `python3 "$CHECK" red "$OUT/red.json" --test tests/test_case.py --expect "expected specific assertion" -- python3 -m unittest tests.test_case`. In the fixed checkout use green with the same file, test and command, replacing the expected failure text with a positive success marker such as "Ran 1 test". Use the same test inputs. Inspect the assertion, skip count and environment. Do not reset user edits.
- **Runtime** run `python3 "$CHECK" record "$OUT/run.json" --expect "observable output" -- python3 smoke.py` and then `python3 "$CHECK" verify "$OUT/run.json"`. The receipt covers Git inputs and a command outcome. Inspect the real application or output separately. Ignored files, external dependencies and installed binaries require independent checks.

Stop at verified success, a demonstrated limit, an explicit time limit or a concrete blocker. State which candidates lost and why, what broke, how to replay it and what was simplified when applicable. Report measured result vs goal, invariant checks, residual uncertainty and cleanup. Never present a partial gain as full success.

Inspired by [Be Delusional](https://github.com/DannyMac180/skills/tree/main/be-delusional), [Megacooking](https://github.com/mameli/skills/tree/main/skills/megacooking) and [xqc-skills](https://github.com/mattppal/xqc-skills).
