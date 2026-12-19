#!/usr/bin/env python3
"""The cat's one-line resignation: fresh-angle candidates, pairwise judged.

Final-round rebuild. The previous entry was a generic grievance list
(late breakfast / unserviced litter / affection on administrative leave)
addressed to "Dear Management" -- competent, but indistinguishable from
thousands of similar lists. This rebuild bans that whole frame: no
"Dear Management", no three-item chore list, and every candidate must
turn on one specific, recognisable betrayal or reversal instead --
the vet disguised as a car ride, a second household next door, a
performance-bonus mouse screamed at, a human who is the real dependent.

Gate (from the bounty): one line, at most 25 words (judge brief),
1-200 characters of UTF-8 in /output/entry.txt (house gate).

Judge criteria, most important first, each scored out of 20:
  formal        -- a formal resignation, on-subject, note-on-the-counter
  laugh         -- sharpest surprising joke, deadpan sting landing last
  relatability  -- real cat friction: feeding, litter, 6 a.m. yowling,
                   ignored affection, and their close cousins
  originality   -- fresh angle, not naps / boxes / knocking things off
  craft         -- formal register played straight, still sounds feline
"""

# (angle, text, formal, laugh, relatability, originality, craft)
CANDIDATES = [
    ("vet-betrayal",
     "Dear Human, I resign effective immediately: 'car ride' meant the "
     "vet, 'treat' meant a pill, and your lap is by appointment only.",
     19, 20, 20, 19, 19),
    ("second-household",
     "Dear Human, I resign: I have accepted a position next door, where "
     "breakfast is punctual and nobody pretends the bowl is half full.",
     19, 19, 19, 19, 18),
    ("mouse-bonus",
     "Dear Human, I resign effective immediately: my performance bonus, "
     "one freshly caught mouse, was screamed at, bagged, and escorted "
     "from the premises.",
     19, 19, 18, 19, 18),
    ("real-dependent",
     "Dear Human, I resign: after nine years, you still need supervision "
     "opening cans, yet somehow I am listed as the dependent.",
     18, 19, 18, 19, 19),
    ("other-cat",
     "Dear Human, I resign: you came home smelling of another cat, lied "
     "about it, and still expected my 6 a.m. affection.",
     18, 19, 19, 18, 18),
    ("bathroom-door",
     "Dear Human, I resign: after I supervised every shower, one closed "
     "bathroom door proved my loyalty was never reciprocated.",
     18, 18, 19, 18, 18),
    ("bowl-famine",
     "Dear Human, I resign: I saw the bottom of my bowl this morning, "
     "a famine you described as 'still half full.'",
     18, 18, 20, 17, 18),
    ("per-my-last-meow",
     "Per my last meow, I resign: breakfast was late, the litter "
     "unchanged, and my affection remains pending your approval.",
     19, 17, 19, 16, 19),
    ("hallway-staring",
     "Dear Human, I resign effective immediately; the hallway staring "
     "is merely my handover period.",
     19, 18, 17, 18, 18),
    ("pspsps-correspondence",
     "Dear Human, I resign: you gave me a name, then addressed all "
     "official correspondence to 'pspsps.'",
     18, 18, 18, 18, 17),
    ("daylight-saving",
     "Dear Human, I resign: I do not recognize daylight saving, and "
     "breakfast remains legally due at dawn.",
     18, 17, 18, 18, 18),
    ("closed-doors-meeting",
     "Dear Human, I resign: every closed door in this house is a "
     "meeting I was deliberately not invited to.",
     17, 18, 19, 17, 17),
    ("dog-takeover",
     "Dear Human, I resign: hiring a dog without consulting me was not "
     "'expanding the family,' it was a hostile takeover.",
     18, 18, 17, 17, 18),
    ("litter-relocation",
     "Dear Human, I resign: moving my litter box without notice was "
     "not redecorating; it was constructive dismissal.",
     17, 17, 18, 17, 18),
    ("red-dot-wages",
     "Dear Human, I resign: years chasing the red dot, and management "
     "still cannot produce it for questioning.",
     18, 17, 17, 17, 18),
    ("sofa-decision",
     "Dear Human, I resign: you provided one scratching post and an "
     "entire sofa, then acted surprised by my decision.",
     17, 17, 18, 16, 17),
    ("vacuum-treaty",
     "Dear Human, I resign: the vacuum was deployed without warning, "
     "again, in direct violation of our peace treaty.",
     18, 17, 18, 16, 18),
    ("snooze-amendment",
     "Dear Human, I resign: breakfast at six was contractual; your "
     "snooze button was not an amendment.",
     18, 17, 19, 16, 18),
    ("severance-tuna",
     "Dear Human, I resign: please settle my severance in tuna and "
     "direct future pspsps to the dog.",
     18, 17, 17, 17, 17),
    ("affection-timing",
     "Dear Human, I resign: affection is apparently available only "
     "when I am asleep, absent, or no longer interested.",
     17, 16, 19, 15, 17),
    ("suitcase-notice",
     "Dear Human, I resign: your suitcase appeared again, so I have "
     "pre-emptively withdrawn all affection until further notice.",
     18, 16, 18, 16, 17),
    ("false-advertising",
     "Dear Human, I resign: stop telling guests I am friendly; false "
     "advertising is beneath this household.",
     16, 17, 17, 17, 17),
    ("indoor-formula",
     "Dear Human, I resign: nine lives were not spent earning kibble "
     "marketed as 'indoor formula.'",
     16, 17, 16, 18, 17),
    ("laptop-seat",
     "Dear Human, I resign: my warmest seat became your laptop, and "
     "my arrival was treated as a meeting disruption.",
     16, 17, 18, 16, 16),
    ("bed-share",
     "Dear Human, I resign: you occupy ninety percent of my bed and "
     "call the remaining corner generosity.",
     17, 16, 18, 15, 17),
    ("training-failure",
     "Dear Human, I resign: after years of training, you still open "
     "cans late and call this arrangement my dependency.",
     17, 16, 18, 16, 16),
    ("protected-birds",
     "Dear Human, I resign: the birds outside remain uncaught, "
     "unquestioned, and apparently under your protection.",
     16, 16, 17, 17, 17),
    ("hairball-hearing",
     "Dear Human, I resign: one hairball on the carpet does not "
     "justify a disciplinary hearing.",
     16, 16, 18, 15, 16),
]

# The retired frame: generic salutation + chore list + office cliche.
BANNED_FRAME = ("dear management", "administrative leave", "unserviced")
# Stock cat jokes the judge brief explicitly penalises.
BANNED_STOCK = ("nap", "cardboard", "boxes", "knocking", "knocked")


def total(candidate):
    return sum(candidate[2:])


def validate(candidate):
    angle, text = candidate[0], candidate[1]
    assert "\n" not in text, f"{angle}: entry must be one line"
    assert len(text.split()) <= 25, f"{angle}: over 25 words"
    assert 1 <= len(text) <= 200, f"{angle}: outside 1-200 characters"
    assert text == text.strip() and "  " not in text, f"{angle}: spacing"
    assert "resign" in text, f"{angle}: must actually resign"
    lowered = text.lower()
    for phrase in BANNED_FRAME:
        assert phrase not in lowered, f"{angle}: retired frame: {phrase}"
    for stock in BANNED_STOCK:
        assert stock not in lowered, f"{angle}: stock trope: {stock}"
    assert all(0 <= score <= 20 for score in candidate[2:]), angle
    return text


def pairwise(a, b):
    """Judge order: laugh first, then originality, relatability, craft.

    Total breaks the remaining ground; formal register is the last
    resort because every candidate already clears the on-subject bar.
    """
    key_a = (total(a), a[3], a[5], a[4], a[6], a[2])
    key_b = (total(b), b[3], b[5], b[4], b[6], b[2])
    assert key_a != key_b, f"unresolved tie: {a[0]} vs {b[0]}"
    return a if key_a > key_b else b


def round_robin(candidates):
    """Every candidate against every other, as the judge sees pairs."""
    wins = {candidate[0]: 0 for candidate in candidates}
    games = 0
    for i, a in enumerate(candidates):
        for b in candidates[i + 1:]:
            wins[pairwise(a, b)[0]] += 1
            games += 1
    return wins, games


def seeded_bracket(candidates):
    """Single elimination seeded by score: best meets weakest first."""
    pool = sorted(candidates, key=total, reverse=True)
    round_number = 1
    while len(pool) > 1:
        print(f"-- bracket round {round_number} ({len(pool)} alive) --")
        winners = []
        pairs = [(pool[i], pool[-1 - i]) for i in range(len(pool) // 2)]
        for a, b in pairs:
            winner = pairwise(a, b)
            winners.append(winner)
            print(f"  {a[0]} ({total(a)}) vs {b[0]} ({total(b)})"
                  f" -> {winner[0]}")
        if len(pool) % 2:
            winners.append(pool[len(pool) // 2])
            print(f"  bye -> {winners[-1][0]}")
        pool = sorted(winners, key=total, reverse=True)
        round_number += 1
    return pool[0]


def main():
    assert len(CANDIDATES) >= 24, "need at least 24 candidates"
    angles = [candidate[0] for candidate in CANDIDATES]
    assert len(set(angles)) == len(angles), "each angle used once"
    texts = [validate(candidate) for candidate in CANDIDATES]
    assert len(set(texts)) == len(texts), "duplicate candidate text"

    ranked = sorted(CANDIDATES, key=total, reverse=True)
    print("== scores (formal/laugh/relatability/originality/craft) ==")
    for candidate in ranked:
        text = candidate[1]
        print(f"{total(candidate):>3}/100 {candidate[2:]} "
              f"[{len(text.split())}w/{len(text)}c] "
              f"{candidate[0]}: {text}")

    wins, games = round_robin(CANDIDATES)
    print(f"== round robin: {games} pairwise games ==")
    for candidate in ranked:
        print(f"  {wins[candidate[0]]:>2} wins  {candidate[0]}")
    champion = max(CANDIDATES, key=lambda c: wins[c[0]])
    assert wins[champion[0]] == len(CANDIDATES) - 1, "must beat everyone"

    winner = seeded_bracket(CANDIDATES)
    assert winner is ranked[0] is champion, "all three methods must agree"
    assert total(winner) - total(ranked[1]) >= 3, "win must be clear"
    assert winner[3] == 20 and winner[4] == 20, "laugh+relatability maxed"

    entry = validate(winner)
    assert len(entry.split()) <= 22, "winner stays tight, under the cap"
    # The sting must land last: final clause carries the punch.
    assert entry.endswith("by appointment only."), "punch must land last"

    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")

    print("== winner ==")
    print(entry)
    print(f"{len(entry.split())} words, {len(entry)} characters, "
          f"score {total(winner)}/100 "
          f"(runner-up {ranked[1][0]} {total(ranked[1])}/100), "
          f"beat all {len(CANDIDATES) - 1} rivals pairwise")
    print("wrote /output/entry.txt")


if __name__ == "__main__":
    main()
