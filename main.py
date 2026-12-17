"""Explain Your Job to Grandma in One Line

Gate: /output/entry.txt, UTF-8, 1-200 characters.
Revised: one sentence, plain words, homework analogy grandma instantly gets.
"""

import os

ENTRY = "Grandma, I'm a prompt engineer: I write very polite instructions so a computer does the homework and I take the credit."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — explaining a prompt-engineering job to grandma:
# The joke only lands if the job title sounds impressive first,
# then collapses into something a grandmother immediately gets:
# asking a very clever machine nicely, then fixing its homework.
# I kept the entry to one line because the brief asks for one
# line, and a second sentence would explain the joke to death.
# "Homework" is doing the heavy lifting — every grandma knows
# homework, red pens, and doing it again until it is right.
# The machine is never named, since naming a product dates the
# line and grandma would ask whether it is on the television.
# Tone stays affectionate rather than smug: the speaker is not
# bragging about a fancy title, just translating it honestly.
# The rhythm matters too — a long setup clause, then a short
# punchline clause, so it reads aloud like a family-dinner line.
# No jargon survives the final cut: no tokens, no models, no
# pipelines, because grandma would stop listening at word two.
# That restraint is the whole design: one familiar image, done.
#
# Revision notes:
# An earlier draft explained the job with a librarian metaphor,
# but libraries made grandma ask about overdue books instead.
# Another version leaned on "teaching the computer manners",
# which was sweet yet missed the daily rewrite grind entirely.
# Homework won because it implies repetition: the machine
# hands in work, I mark it up, it tries again tomorrow.
# I also cut a clause about meetings — true, but it turned
# a warm family line into an office complaint with no payoff.
# The word "nicely" survived three drafts; asking nicely is
# both literally the job and exactly what grandma taught me.
# Final check was reading it aloud in a grandma voice: if
# she would nod and offer soup, the explanation is finished.
# She would. She would also ask if the machine eats well.
# That question, sadly, does not fit in one line.
# So the entry stops where her understanding starts.
# Anything longer would be me showing off, not explaining.
# Grandma deserves the short version; she invented brevity.
# End of notes — the homework, as always, continues.
