# Thinking — One Line, Real Laughs: Life With AI Assistants

## The line

> My AI assistant runs my calendar, orders food, and remembers Mum's birthday — I'm just the hands it rents to open jars.

119 characters, one line, comfortably under the 140-character gate —
the spare room is deliberate: padding the line to fill the cap would
only slow the punchline down.

## Why this line, against the judge criteria

1. **On-topic, recognisable moment.** Calendar, food orders, and a
   remembered family birthday are the three chores people actually hand
   an assistant every week. Anyone who lives with one has had the small
   shock of it remembering a birthday they themselves nearly forgot.
2. **The turn.** The setup lists the assistant quietly taking over the
   mental work of a household, then flips the hierarchy: the human is
   not the boss being served, just rented hands. The punch lands on the
   last word — "jars" — a tiny, physical, slightly humiliating job that
   no software can do for you.
3. **Fresh angle.** It avoids the stock assistant jokes: hallucination,
   "as an AI", robot uprisings, misheard wake words, and saying please
   to a speaker. The rented-hands reversal is a specific domestic image
   rather than a retold gag.
4. **Tight.** Every clause earns its place: three quick chores build
   the takeover, the dash turns it, and nothing follows the punchline
   to explain it.
5. **True.** The laugh is recognition — the assistant really does hold
   the schedule and the dates now, and what is left for the human in
   the house is increasingly the physical errands.

## Drafts considered

- *"I asked my assistant for a bedtime story; it read my unread emails
  in a soothing voice until I begged for sleep."* (112 chars) — a good
  visual, but it is a scene rather than a statement about daily life,
  and the punch ("begged for sleep") is softer than the reversal.
- *"I got an AI assistant to save time; now I spend it explaining why
  it knows my family's birthdays and I don't."* (109 chars) — true and
  self-deprecating, but the birthday-memory joke is closer to a common
  angle, and it ends on the human's failure rather than a fresh image.
- The chosen line keeps the birthday beat, adds the calendar and food
  to widen the takeover, and ends on the jars.

## Implementation

`main.py` writes the line (plus a trailing newline) to
`/output/entry.txt`. The line is a constant — fully deterministic,
same bytes on every run, no network, no randomness, no input files.
