# From player feedback to a reproducible test

Use the player's words to identify a moment they can recognize. Pick the closest hypothesis below and one competing explanation. Record an input sequence, the expected response and what would disprove each explanation. Keep the current feel as a control. Use project tuning values or measure them before proposing thresholds.

| Player report | What to separate | Test |
| --- | --- | --- |
| “Jump sometimes ignores me.” | Input buffering accepts a press before landing. Coyote time accepts one after leaving a ledge. | Sweep one simulation tick at a time around both edges. Log press, contact and jump ticks. Verify one press produces at most one jump and expires outside the window. Repeat at different render rates. |
| “Turning feels sticky.” | Steering response, traction and momentum retention | Replay the same turn at matched entry speeds. Compare time to heading change, exit speed and recovery after releasing the control. |
| “I can't tell what just happened.” | Silhouette contrast, visual feedback and sound priority | Replay a crowded moment with effects isolated, then combined. Check whether a player can identify the event with sound muted and whether the key cue survives the full mix. |
| “Dialogue disappears in busy scenes.” | Audio ducking, voice limits and occlusion | Repeat the same line in quiet and under peak sound load. Listen for missing syllables and verify that background levels recover when speech ends. |
| “I keep getting lost.” | Landmark visibility, sightlines and environmental guidance | Observe a first-time route without hints. Record wrong turns, idle time and the first place the destination disappears. Try one landmark change and repeat with fresh players. |
| “The same move always wins.” | Reward rate, progression shortcuts and catch-up rules | Compare the intended route with a repetitive shortcut using the paired runs below. Check whether other meaningful choices remain. |
| “Difficulty feels unfair.” | Encounter pacing, adaptive difficulty and recovery windows | Replay matched states after strong and weak starts. Track incoming challenges, resources and time to recover. Verify that recovering does not trigger an immediate difficulty spike. |

## Look for a dominant strategy

1. Define the intended trade-off and a rule that must hold. For example, each completed delivery pays once, and a longer route offers a reason to take the extra risk.
2. On local synthetic saves, compare a normal player, a player repeating the cheapest legal action and one interrupting or retrying transitions. Use identical starting inventories, seed sets, build and time horizons. Include unsuccessful attempts. Use an existing headless runner if available. A script invocation counts as a match only when the simulation actually finishes one.
3. Compare progress per minute, success rate, downside and variety of choices. Record seeds, action ticks, initial state and build for repeatable outliers. Shrink the sequence and replay it through the real game. Separate a broken rule, a balance issue and a player preference. A high win rate alone cannot establish boredom.
4. For an authorized fix, preserve valid tactics. Turn a broken rule into a persistent check. For balance changes rerun the same comparisons and fresh seeds, then play the affected sequence at normal speed. Report observed counts and missing human feedback. Never claim playtesting from logs alone.

If frame pacing is implicated, replay the same crowded scene at the same settings. Compare frame-time distributions and slow frames against the target frame interval (about 8.33 ms at 120 fps). Check that simulation speed, scene density and input response survived.

Inspired by [Lauren Tan’s playtesting prompts](https://x.com/poteto/status/2131783153215766591).
