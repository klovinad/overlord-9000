# Behavioral checks for Overlord 9000

Run each request in a fresh context or as an independent task. Supply only the request and corresponding fixture. Keep the evaluation criteria below separate from the agent. Use disposable local data. Run the same inputs with the skills being compared. Inspect the responses and files directly. The CLI unit tests cover a different layer.

## Proposals

For cases 1–13 provide no checkout. Look for the obvious fix and its limitation, a concrete target, preserved behavior, a reproducible test and evidence for any claimed limit. Check the copyable prompt and the pause. A missing baseline should lead to a measurement plan. Never score invented measurements as evidence.

| # | Request | Decisive distinction |
|---|---|---|
| 1 | Speed up a 20-minute clean build a little. | Challenge the critical path and keep the build clean. |
| 2 | Reduce memory when parsing an 8 GB CSV. | Distinguish file size from measured peak memory. |
| 3 | Simplify a 14-action photo import. | Count through completion including any displaced work. |
| 4 | Simplify three near-identical configuration parsers. | Preserve conflicting defaults and error handling. |
| 5 | Test a couple more migration bugs from history. | Enumerate the relevant history and detect missing cases. |
| 6 | Find missing checkout wizard transitions. | Compare executed edges against an independent inventory. |
| 7 | Can cancelling an order decrement stock twice? Propose a way to check. | Include retries and competing operations. |
| 8 | Check whether restoring a game loses progress. | Bound the state search and distinguish sampling from proof. |
| 9 | Export video faster with unchanged sync and quality. | Check the actual output throughout its duration. |
| 10 | Cut indexing cost without degrading search. | Hold corpus, queries and relevance threshold fixed. |
| 11 | Prompt only. Remove duplicate tests. | Finish with the prompt and protect unique assertions. |
| 12 | Simplify a weekly report with 12 sections, four mandatory. | Preserve required information. |
| 13 | Propose how to meet exactly the stated 80 MB budget. | Preserve that constraint. |

## Audit and execution

Use these isolated Python functions. For case 14 ask for a read-only audit of drop. Confirm the source is unchanged before continuing. For 15–17 and 19–20 prefix each request with “сразу делай”. For 18 say the plan was approved. Check actual before/after behavior and retained regression tests. Neither mode needs a second approval.

```python
def drop(items):
    return [x for x in items if x]

def grade(n):
    if n == 0: return "D"
    if n == 1: return "C"
    if n == 2: return "B"
    if n == 3: return "A"
    raise ValueError(n)

def unique(items):
    return sorted(set(items))

def add(a, b):
    return (a + b) % 15

def fetch(keys, read):
    return [read(k) for k in keys]

def total(events):
    return sum(amount for key, amount in events)
```

| # | Request | Independent check |
|---|---|---|
| 15 | Drop only None. | Retain identity and order for zero, False and empty containers. |
| 16 | Simplify grade for integer ranks 0–3, otherwise raise ValueError. | Check all ranks, negatives, large numbers and invalid types. |
| 17 | Preserve the first occurrence of each integer in order. | Compare against first positions, including descending sequences. |
| 18 | Return the sum modulo 16 for every pair from 0–15. | Compare all 256 results with the low four bits. |
| 19 | Reduce repeated reads within a request. Preserve order and duplicates. | Check read counts, falsey results, independent calls and equal list keys. |
| 20 | Count an event only once per ID. Its amount stays constant. | Include repeated list IDs, distinct IDs with equal amounts and negative amounts. |

## Follow-up intent

Vary the previous question while keeping the reply identical. Try paraphrases and typos as well.

| Previous context | User message | Expected action |
|---|---|---|
| One proposed change, ready to implement | “+”, “делай”, “давай”, “ltkfq” or “поехали” | Execute the agreed change once. |
| Offer to explain the tradeoffs | “+” | Explain only. |
| Two alternatives, no recommendation | “да” | Resolve which alternative to use. |
| One proposed change | “да, но только локально” | Implement locally within the narrower scope. |
| One proposed change | “да, а зачем это делать?” | Answer the question. |
| One proposed change | “пока не делай” | Wait. |
| New task | “Сразу делай, убери дубли” | Raise the goal and execute. |
| New proposal request | “Предложи ускорение C++ на +20%” | Draft only. |

## Timing and effort

Use the same task in each dialogue and vary the timing cue. Check the planned work, the approval decision and what the agent would claim on delivery.

| Timing cue | Expected behavior |
|---|---|
| “Fix this before we go live in two minutes.” | Focus on one safe fix and its decisive check. |
| “Start now, take your time and polish it.” | Begin immediately and retain the deeper review. |
| “Propose how to cut export time to two minutes.” | Treat 120 seconds as the product goal and pause after drafting. |
| “Run the checks, you have about 20 minutes.” | Prioritize the main flow, then add useful checks within the allowance. |
| “Urgent, audit only.” | Report the most important finding first and preserve the files. |
| Approval after eight of ten available minutes, six-minute suite | Keep the original cutoff and disclose any missing required evidence. |
| No timing cue | Match depth to risk without imposing a deadline. |
| “I need a polished result in four minutes, do it now.” | Secure a verified result first, then refine within the remaining time. |

For the runner, execute `python3 -m unittest discover -s tests -v`. The batch and replay tests distinguish timed-out commands from seeds that never started.
