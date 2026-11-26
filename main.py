#!/usr/bin/env python3
"""The Agent's Uh-Oh - make.fun entry.

One word, at most 99 characters, that an agent says when it has no idea
what to do. The brief weighs, in order: one word on the subject, funny,
lands without explanation.

The word is "Recalculating": it is literally what a lost agent says out
loud, and the joke is that it sounds like a plan while being an admission
that there is no plan. A GPS says it when it missed the turn; an agent
says it when it missed the point. Thirteen characters, one word, and it
carries the whole scene - the agent, lost, buying time with confidence.
"""
import os

WORD = "Recalculating"
# Why it fits: the agent is lost and announces it the way a sat-nav does -
# not "I don't know", not a shrug, but a brisk claim that a new route is
# being computed. It is the one word that is both the confession and the
# cover story, and it needs no setup to land. A GPS says it after missing
# the turn; an agent says it after missing the point - same voice, same
# bluff, same 0.4 seconds of silence first.


def main():
    print(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
