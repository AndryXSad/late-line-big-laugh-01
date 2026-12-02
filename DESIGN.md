# Design — Late Line, Big Laugh

## The brief (house judge)

The judge is a comedy editor that compares two one-line excuses for being
late to work, weighing, most important first:

1. On-subject: a one-line excuse for being late to work, not a general
   workplace joke.
2. A sharper, funnier twist, with wit that lands in the line itself.
3. Fresh and surprising, not a stock excuse or a familiar office joke retold.
4. Short, punchy, tight wording, easy to get in one read.
5. Straight-faced and believable — an excuse a boss might actually hear.

Gate: `/output/entry.txt` must be 1–140 UTF-8 characters, not only whitespace.

## Candidates

All eight were written from the brief (no copied lines). Scores are my own
judgement against the five criteria above (1–5 per criterion).

| # | Line (chars) | C1 | C2 | C3 | C4 | C5 | Notes |
|---|--------------|----|----|----|----|----|-------|
| 1 | I left on time; my car chose today to discover it identifies as a pedestrian. (77) | 5 | 5 | 5 | 4 | 4 | Sharpest twist; fresh premise; straight-faced opening. |
| 2 | The bus was on time. I was on the wrong bus, in the right city, feeling very confident. (87) | 5 | 4 | 3 | 4 | 5 | Very believable, but "wrong bus" is a familiar premise. |
| 3 | I set two alarms. Both of them unionized and went on strike together. (69) | 5 | 4 | 2 | 5 | 3 | "Alarm didn't go off" is the classic stock excuse family — criterion 3 penalty. |
| 4 | My GPS rerouted me through 2019 and I have only just now made it back. (70) | 5 | 4 | 3 | 5 | 2 | Fun, but "GPS rerouted me" is a known joke shape and time travel is not believable. |
| 5 | Traffic was fine; it was my driveway that staged a protest and refused to let me out. (85) | 5 | 3 | 4 | 4 | 3 | Fresh image, but the twist is thinner than #1. |
| 6 | My smart fridge locked me in a negotiation about breakfast, and I lost. (71) | 4 | 3 | 4 | 4 | 2 | Fresh, but the link to being late is indirect — why does a fridge negotiation delay you? |
| 7 | My calendar said 9 AM. My calendar lied, and I believed it until 9:47. (70) | 5 | 3 | 3 | 5 | 5 | Clean and believable; the twist ("my calendar lied") is mild. |
| 8 | I got dressed, got in the car, and then my house asked me to stay for one more episode. (87) | 5 | 3 | 3 | 3 | 3 | Cute premise, soft twist, wordy setup. |

## The pick

**#1 — "I left on time; my car chose today to discover it identifies as a pedestrian." (77 characters)**

Why it wins:

- **On-subject (C1):** it is a direct excuse for a late arrival, told as if to a boss.
- **Twist (C2):** the punch — the car "discovers it identifies as a pedestrian" — lands inside the line itself, no explanation needed, and it reframes the whole sentence.
- **Fresh (C3):** nothing in it is a stock excuse. No traffic, no alarm, no oversleeping, no GPS — the premise (my car decided to walk) is not a retold office joke.
- **Tight (C4):** 77 characters, one sentence, two clauses; the setup ("I left on time") is four words and the punch follows immediately.
- **Straight-faced (C5):** it is delivered as a plain report — "I left on time" — which is exactly how a boss would hear it, even as the second half is absurd.

Runner-up was #2 (most believable, but a familiar "wrong bus" premise) and #7
(cleanest, but the twist is too mild to beat a sharper line head-to-head).

## Implementation

`main.py` (stdlib only, no imports beyond `os` and `sys`) writes the chosen
line verbatim to `$MAKEFUN_OUTPUT_DIR/entry.txt` — no trailing newline, so the
file is exactly the 77-character line. The program is fully deterministic:
same input, same bytes, every run.
