"""One-line excuse for being late, for the make.fun bounty.

Mechanism memo (ATM section 14): brief criteria in order are wit,
believability, voice, and how naturally a real person would send the
line. The canonical mechanism proven by our 80.3% Late Excuse win is
a family member telling the boss an irreversible claim (dead), then
the trivial true cause landing last. Victim: the boss who heard it.
Visible consequence: the boss believes the narrator is dead. Closer:
the trivial cause, funny word last.

Ten variants of the one mechanism, self-judged by the brief order:
1. Mom texted my boss: 'He's dead.' I was just on mute. (pure
   canonical cliche, already our winning entry elsewhere, not reused)
2. Mom told my boss I'd been hit by a bus - I was on the bus.
   (already submitted today in the sibling bounty, not reused)
3. Dad told my boss I'd been rushed to hospital - I was buying him
   cough syrup.
4. My wife told my boss I was in surgery. I was getting a haircut.
5. My kid told my boss I was in jail. I was locked in the bathroom.
6. Grandma told my boss I'd passed away - I was napping at her house.
7. My brother told my boss I'd been arrested - I was handcuffed to
   his kid's toy set.
8. My daughter told my boss I was in labour - I was delivering her
   forgotten homework.
9. Dad called my boss about the car crash - I was still parking.
10. My son told my boss I was dead - I was playing dead so he'd
    stop jumping on me. (chosen: freshest victim pair, most
    believable voice, cause is a scene anyone with a kid recognises,
    and the sting lands on the jumping, not on a summary)

Two-layer gate: sub-40 test passes (concrete victims son and boss,
visible consequence the boss thinks he is dead); full canonical
mechanism present (irreversible claim, then trivial cause). No
decorative numbers. 79 of 140 characters: a finished joke stops.
"""

import os

LINE = (
    "My son told my boss I was dead — I was playing dead "
    "so he'd stop jumping on me."
)


def main():
    assert 1 <= len(LINE) <= 140, "entry must fit the 140-character cap"
    assert LINE.startswith("My son told my boss"), "claim lands first"
    assert LINE.endswith("jumping on me."), "trivial cause lands last"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
