# Candidates — Funniest CAPTCHA One-Liner

Competition: u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15
Judge standard: the judge brief in the kit's RULES.txt, read verbatim. Criteria, in order:
1. One line a CAPTCHA says to a human proving they are not a robot.
2. The joke lands on the first read — a real twist or a real sting, not a riddle.
3. The machine's own voice: polite, suspicious, faintly smug, only a CAPTCHA could say it.
4. Tight within 200 characters, no warm-up, no second line, no padding.
5. A fresh angle, not a robot joke everyone has already read.
Randomness is not a joke, rudeness alone is not a joke, shock value alone does not count.
Every count below was verified with Python len() on the exact string.

## Chosen

### R2 — Quick re-review revision, pasted verbatim (123 characters)
"Please select every crosswalk carefully. Our self-driving cars only brake for verified humans, and you're still unverified."

This is the Quick (Smart) re-review revision, pasted verbatim — not paraphrased, not edited. The re-review scored R1 below 23/25, below the 24/25 floor. This revision replaces R1 as the winner in main.py, in the static entry.txt, and in the README. Character count verified with Python len() on the exact string: 123, within the 200-character gate.

### R1 — Quick revision, pasted verbatim (152 characters) — superseded by R2 above
"Thank you for labelling another crosswalk for our self-driving cars. One more and we'll believe you're human; two more and they might even stop for you."

This is the Quick (Smart) revision, pasted verbatim — not paraphrased, not edited. First review scored the F1 line below 21/25: the angle was too common ("too fast, too perfect, so not human" is a worn-out CAPTCHA joke) and the setup was slow (the first sentence was a setup the joke did not need). This revision replaces F1 as the winner in main.py and in the README. Character count verified with Python len() on the exact string: 152, within the 200-character gate.

### F1 — too fast, too sure (112 characters) — superseded by R1 above
"Please click 'I'm not a robot' again, but slower. You did it in 0.4 seconds, and only a robot is ever that sure."

Why it wins: the twist inverts the test itself. Clicking fast and confidently is exactly what gives you away as a robot, so passing quickly becomes failing. That lands on the first read (criterion 2), it is a concrete CAPTCHA action with a measured number, 0.4 seconds (criteria 1 and 4), the voice is a polite instruction curdling into suspicion and smugness (criterion 3), and the angle is timing and hesitation, not the saturated traffic-light or grid jokes (criterion 5). The sting lands on the human: your certainty is the evidence against you. This line is written to beat a first-place entry head-to-head, not just to clear a bar.

## Rejected

### C2 — traffic-light mistake (125 characters)
"Please select all traffic lights. If you miss one, congratulations: that mistake is the most human thing you have done today."

A good inversion — a mistake proves humanity — with a clear sting, but traffic lights are the most saturated CAPTCHA angle in the field, so criterion 5 is its weak point against a strong first place.

### C3 — robot judge (120 characters)
"I am a robot, and I will decide whether you are human today. Please begin by failing this test the way only a human can."

A fresh meta angle, but "failing the way only a human can" needs a second read to parse, so criterion 2 is weaker than F1, and the sting is blunter.

### C4 — wobbly letters (106 characters)
"Please type the wobbly letters below. I can read them perfectly, which is exactly why I am the one asking."

Specific and machine-voiced, but the punch is a shrug rather than a sting: it explains the setup instead of landing on the human.

### C5 — make a mistake (106 characters)
"To prove you are human, please make one honest mistake. Robots never do, and I will be watching for yours."

The same inversion as C2, but abstract — no concrete CAPTCHA action, so criterion 1 is weaker, and "I will be watching" is menace without the smug politeness of F1.

### C6 — grid, self-selection (115 characters)
"Select every square containing a human. Take your time: the last visitor selected himself, and I had to let him in."

A funny image, but the logic needs a second read (why did selecting himself get him in?), so criterion 2 fails against F1.

### C7 — hesitation, softer (123 characters)
"You ticked 'I'm not a robot' without hesitating. Humans hesitate. Please try again, and this time, doubt yourself a little."

The same family as F1, but it opens with an accusation instead of a polite CAPTCHA instruction, and "doubt yourself a little" is a softer sting than "only a robot is ever that sure".

### C8 — slow clicking, explained (125 characters)
"Please prove you are human by clicking slowly. Robots click in 0.4 seconds; humans click like they have somewhere else to be."

It explains its own joke instead of landing it; the closing image is a shrug, not a twist, so criterion 2 is weaker than F1.

## Note on the brief's drafts
The six pi screening drafts in the build brief were read only as reference. None of them is used here, verbatim or lightly edited. Every line above, including the chosen F1, was written in this session and scored against the RULES.txt judge brief.
