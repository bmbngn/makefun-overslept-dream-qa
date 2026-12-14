#!/usr/bin/env python3
"""One-line oversleeping excuse for make.fun bounty
u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.

Gate (official kit competition.yaml): one UTF-8 text of 1 to 120
characters written to /output/entry.txt. Judge brief, in order:
it must work as an excuse for oversleeping; the comic turn must be
fresh; setup and punch land inside the one line; specific concrete
detail carries the joke rather than vague groaning about alarms,
mornings and Mondays; tight, rhythmic wording.

Selection audit (scored against the judge criteria in order;
character counts computed, not estimated):

  WINNER (114 chars): mid-presentation in a dream, 40 people,
  stayed for questions, woke at 9:40. Angle: professional courtesy
  as the cause of oversleeping. The speaker did not fail to wake;
  they declined to leave. "Couldn't walk out on 40 people" imports
  meeting etiquette into a dream, and "stayed for questions" is
  the punch — the most dutiful, least necessary part of any
  presentation is what cost the morning. No alarm appears at all,
  which sidesteps the brief's warning about vague alarm groaning.

  Arithmetic audit: two numbers, both load-bearing and consistent.
  40 people makes walking out socially impossible (40 is a room,
  not a chat); 9:40 is unambiguously overslept without needing a
  second time to subtract from. Nothing else is quantified, so
  nothing can contradict either figure.

  Why the rivals lost:
  - Five alarms / playlist: tidy, but alarms are the field's
    default subject and the brief explicitly discounts them; the
    playlist simile also needs a beat of unpacking.
  - Cat negotiation 6:58 to 9:15: concrete and warm, but pet
    excuses are a crowded shelf, and the arithmetic invites
    questions (why would the cat delay her own breakfast?).
  - Dreamt I got up / still buffering: the false-awakening dream
    is genuinely common, which makes it relatable but reheated —
    exactly what this judge says they have heard twice.
  - Blanket custody court: fresh image, but it is a joke about a
    blanket, not a reason for sleeping in; criterion 1 risk.
  - Snooze subscription: phone-UI humour, dates fast, and again
    an alarm joke in a field full of them.

  Rejected before scoring: dead phone, power cut, daylight
  saving, "my alarm betrayed me" personification (that is the
  alarm-clock bounty next door), and Monday jokes.

Revision notes: the first draft ended "...so I took questions and
woke up at 9:40" (121 chars, over the 120 gate). "Stayed for
questions" is shorter and funnier — staying is the choice, taking
questions is just the job — and dropping "up" after woke brought
the line to 114 with the rhythm intact: setup, courtesy, punch,
timestamp.
"""

LINE = (
    "I was mid-presentation in my dream and couldn't walk out on "
    "40 people, so I stayed for questions and woke at 9:40."
)

MAX_CHARS = 120


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"gate: {len(text)} chars"
    assert "\n" not in text, "gate: single line"
    assert text.strip(), "gate: not only whitespace"
    text.encode("utf-8")  # gate: UTF-8 encodable
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
