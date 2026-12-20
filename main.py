#!/usr/bin/env python3
"""
One-line alarm clock review entry.

Draft notes (written for this specific bounty, from scratch):

What the prompt is really asking for
------------------------------------
- It is a review, not just an alarm-clock joke. The line should sound like
  somebody rating a product they actually bought and live with every morning.
- It has to land in a single line, under 140 characters, so there is no room
  for a setup paragraph, a second punchline, or explaining the gag.
- The funniest version probably gives the clock a personality. Alarm clocks
  are rude by design: they interrupt sleep, ignore negotiation, and act as if
  the sleeper is the problem. That one-sided power dynamic is the joke engine.
- A star rating up front is useful shorthand. "5 stars" tells the reader this
  is a review in the first seven characters, which buys space for the funny
  part instead of spending words on "I bought this alarm clock and..."
- The ending matters more than the opening. A flat ending like "and I hate
  mornings" is true for everyone and therefore not very funny. The ending
  should flip the blame: the clock behaves badly, yet the owner ends up
  apologizing, obeying, or thanking it.

Judge criteria I am optimizing for
----------------------------------
1. Instantly readable: no parsing puzzle, no obscure reference, no wordplay
   that needs a second pass at 6 a.m. brain capacity.
2. Specific image: a concrete scene beats an abstract complaint. "Screams
   like it caught me stealing" paints a picture; "very loud" does not.
3. Relatable resentment: almost everyone has negotiated with an alarm and
   lost. The line should make a reader nod before they laugh.
4. Review voice: it should read like a marketplace review, slightly
   unhinged, written by someone who both loves and fears the product.
5. Clean finish: the last few words should be the twist, not trailing
   filler. If the joke lands early and then keeps talking, it deflates.
6. Length discipline: aim for 135 characters or fewer so the under-140
   rule is satisfied with margin, even if counting differs by a character.

Candidate lines considered and why they were rejected
------------------------------------------------------
A. "Great alarm clock. It has ruined every morning exactly on schedule."
   - Decent, but "ruined every morning" is a familiar phrasing and the
     rhythm is a little flat. It complains without a vivid scene.

B. "My alarm clock doesn't wake me up, it evicts me from sleep."
   - "Evicts" is a nice verb, but there is no review framing and no twist
     about the owner's behaviour. It feels like a caption, not a review.

C. "Five stars for volume, zero stars for mercy, somehow still five stars."
   - The arithmetic gag is cute, yet it spends many characters on the
     scoring system and never shows the clock actually doing anything.

D. "It beeps like the house is on fire, but the only emergency is my job."
   - Funny contrast, but it drifts away from reviewing the clock and turns
     into a joke about employment. Also slightly long for its payoff.

E. "Snooze button is decorative. This clock negotiates like a hostage taker."
   - Two sentences waste the one-line budget, and the hostage image is a
     bit dark for a light, shareable one-liner.

F. "Woke up before it rang today out of pure fear. Five stars, I guess."
   - The fear angle is good, but "I guess" weakens the ending and the
     clock itself never appears on stage doing something funny.

G. "Sounds like a smoke alarm with a personal grudge against my dreams."
   - Vivid, but it is a description rather than a review, and "personal
     grudge" jokes about alarms are fairly well worn.

H. "Customer service said the screaming is a feature. They were right."
   - I like the deadpan, but it needs the reader to imagine a phone call,
     which is extra machinery for such a short format.

Direction chosen
----------------
Combine the strongest pieces: an upfront star rating for review voice, the
clock screaming as if the owner committed a crime for the vivid image, and
the owner apologizing and getting up anyway for the blame-flip ending. That
gives the line a beginning (rating), a middle (the clock's outrageous
behaviour), and an end (the owner surrendering), all inside one sentence
flow. The word "somehow" is doing quiet work: it signals the owner knows
this relationship is absurd, which is exactly the tone of a funny review.

Small wording decisions
-----------------------
- "5 stars" instead of "Five stars": shorter, more review-like, and the
  digit reads faster.
- "6 a.m." instead of "six in the morning": specific, compact, and every
  reader feels that hour in their bones.
- "caught me stealing" instead of "caught me doing something wrong":
  shorter, more visual, and the false accusation is funnier.
- "I'm the one apologizing" keeps the flip personal. The clock accuses,
  the human apologizes: that inversion is the whole joke.
- Ending on "getting up" grounds it back in the product's actual job. The
  clock wins, the review is five stars, and nobody is happy about it.

Revision pass 1
---------------
- Read the line aloud. "yet somehow I'm the one apologizing" has the stress
  in the right place: the pause after the comma lets the accusation land,
  then "somehow" signals the owner's baffled surrender before the apology.
- Considered swapping "screams" for "shrieks" or "yells". "Screams" won:
  it is the most alarm-like verb, it is shorter than "shrieks at me", and
  it pairs naturally with being caught mid-crime.
- Considered ending at "apologizing" for a tighter snap, but then the
  product never actually succeeds at its job. Keeping "and getting up"
  proves the five stars are earned, which makes the resentment funnier.
"""

import os
from pathlib import Path

# Revision pass 2: tightened the final clause from an earlier draft that
# ended "...apologizing to it and getting up anyway" -- "to it" and "anyway"
# were filler that blunted the ending. The version below keeps every word
# load-bearing: rating, accusation, surrender, and the clock winning.
ENTRY = (
    "5 stars: it screams at 6 a.m. like it caught me stealing, "
    "yet somehow I'm the one apologizing and getting up."
)


def main() -> None:
    # Hard checks before writing anything: the bounty wants one line and
    # strictly under 140 characters, so fail loudly rather than submit junk.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) < 140, f"entry is {len(ENTRY)} characters, must be under 140"
    assert len(ENTRY) <= 135, f"entry is {len(ENTRY)} characters, aim is 135 or fewer"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
