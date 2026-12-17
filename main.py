"""Explain Your Job to Grandma in One Line -- make.fun bounty entry.

Brief: one sentence, at most 25 words, explaining a modern job so a
grandmother both understands it and laughs. Judged pairwise: the line
must genuinely explain a modern job for grandma; beyond that the
funnier, more relatable and more original line wins, with plain words
and tight phrasing settling the rest.

Workshop
--------
Angles: instant clarity first, then laugh. Use domestic language a
grandmother already owns -- keys under mats, raising children, church
groups, opening parcels -- with the absurd twist landing last.
Penalised stock lines: "I fix computers", "I turn coffee into code",
"doctor for computers", "I teach computers to think", "I argue with a
robot all day" (familiar, unspecific). Avoided jobs that need jargon
to parse (SEO, DevOps, Scrum) unless the analogy does all the work.

Candidates (clarity / humor / originality / brevity, each /10):
 1. Prompt engineer: "Grandma, companies pay me to ask a very clever
    robot questions politely, because if I'm rude it confidently makes
    things up." 9/8/8/7
 2. Data analyst: "I stare at thousands of numbers until they confess
    why everyone bought more socks in July." 6/8/8/9
 3. Cloud engineer: "I keep other people's filing cabinets in a
    warehouse nobody can point to, and panic when it rains inside."
    7/8/8/7
 4. UX designer: "I move buttons on phone screens until strangers
    stop pressing the wrong one and blaming themselves." 9/7/7/8
 5. Influencer: "Strangers pay me to film myself opening free boxes
    and act surprised by things I ordered." 9/9/7/9
 6. Social-media manager: "I write jokes for a shoe company online,
    then apologise when the shoes offend somebody." 9/8/8/9
 7. Ethical hacker: "Companies pay me to break into their computers
    legally, then scold them for leaving the key under the mat."
    9/9/7/7
 8. Product manager: "I attend meetings about an app, translate
    everyone's wishes into a list, then get blamed when the list
    changes." 7/8/7/7
 9. QA tester: "I press every button wrong on purpose so customers
    can't discover new ways to break the app first." 8/8/7/8
10. SEO specialist: "I arrange words on websites so Google
    introduces them to strangers before their competitors." 6/6/7/8
11. AI trainer / data labeller: "I spend all day telling a robot
    'that's a cat, that's a bus,' so it can grow up and take my
    job." 9/10/9/7
12. Content moderator: "I look at the internet's worst photos all
    day so your church group never has to." 9/7/8/9
13. Site-reliability engineer: "I babysit the website at 3 a.m. so
    when it falls over, I can pick it up before breakfast." 8/8/7/8
14. Crypto trader: "I buy invisible coins, watch a graph panic, and
    call staring at my phone 'research'." 8/8/6/9
15. Scrum master: "I run meetings asking grown adults what they did
    yesterday, like a teacher whose class earns more than her."
    8/8/8/7
16. Drone-delivery operator: "I fly lunch to strangers by remote
    control and apologise to trees along the way." 9/8/8/9

Head-to-head: influencer (#5) is the fastest laugh but a crowded
field; ethical hacker (#7) has the best single grandma image (key
under the mat) yet is a well-worn explainer; prompt engineer (#1) is
the most 2026 job but needs the longest setup. AI trainer (#11) wins
on understands-and-laughs: labelling cats and buses needs zero
jargon, "grow up" casts the robot as a child grandma has raised
herself, and "take my job" is a modern anxiety delivered as a family
joke, punchline in the final three words. The worker is training
their own replacement, one picture at a time.

Revision pass on #11:
 - "Grandma, all day I tell a robot 'that's a cat, that's a bus,'
   training it to eventually take my job." (20 words; "eventually"
   is filler, "training" colder than the family metaphor)
 - "Grandma, I teach a robot 'cat, bus, cat' all day so one day it
   can do my job without lunch breaks." (21; second laugh, but blurs
   what the job is)
 - "I'm an AI trainer: all day I tell a robot 'that's a cat, that's
   a bus,' training it to eventually take my job." (23; opens with
   the jargon grandma does not know, delays the picture)
 - "Grandma, I spend all day telling a robot 'that's a cat, that's a
   bus,' raising it to take my job." (20; wittiest compression)
 - Chosen (23 words): direct address, full spoken labelling exactly
   as you would teach a toddler, "grow up" before the punchline;
   reads aloud best as speech to a grandmother. Three extra words
   buy warmth and rhythm.
"""

import os

LINE = (
    "Grandma, I spend all day telling a robot 'that's a cat, that's a bus' "
    "so it can grow up and take my job."
)

MAX_WORDS = 25


def main() -> None:
    words = LINE.split()
    assert len(words) <= MAX_WORDS, f"{len(words)} words exceeds {MAX_WORDS}"
    # One sentence: a single terminal full stop, no other sentence ends.
    assert LINE.endswith(".")
    assert LINE.count(".") == 1, "must be exactly one sentence"
    assert "!" not in LINE and "?" not in LINE

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{len(words)} words: {LINE}")


if __name__ == "__main__":
    main()
