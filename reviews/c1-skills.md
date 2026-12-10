# Reviews: c1-skills

Your quick rounds while you build `c1-skills`, and then its major review, once you have snapshotted it and made its full run.
In this step no round adds a subagent, because subagents arrive in `c2-review` and `c3-split`: a round changes or adds a skill, or makes another change the skills need, such as an allow rule (Kind `other`).
Your first round can start from the tutor as it ships, so the baseline is the output without your first change.
The major review covers all four jobs, and its previous step is `c0-baseline`, so compare with your baseline runs.
What it finds becomes the checklists of your reviewer subagents in `c2-review`, so be specific.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261208-195618-agent-architecture-m30-r1, a quick run

**My thoughts:**

The teach file looks very well put together, there are detailed explanations and quizzes. An improvement for the page is adding in more visual representations such as diagrams and graphs to help me visualize the information.
The cheatsheet is very poorly done, I am not a fan of the very brief explanations in the table labeled information and where it goes. A better cheatsheet will include a more detailed snippet as to why the information is important.
The quiz does not show up in the integrated broswer so I am not able to see the way it shows up. But based on the json in addition to the multiple choice questions, I would add true and false as well as some short answers.
The learning records that are produced are good and the user can take away valuable information from them.
The grades results are good and would also be nice in order to see on the browser.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: You asked for true/false and short-answer questions alongside multiple choice, so the new quiz skill requires every quiz of four or more items to include at least one true/false item (a two-option mcq, the form FORMATS.md allows), two short-answer items and one multiple-choice item.

### Round 2

**Run:** bench/runs/_live/20261209-001757-agent-architecture-m30-r1, the quiz-only run

**My thoughts:**

The updated quiz has improved from the last run, I am still not able to see it within the browser. However the addition of the two option multiple choice questions.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: You still could not see the quiz in the browser, so the quiz skill now also writes quiz-pages/NNNN.html, a self-contained page with every item as a card you can answer and a "Show my answers" button, built from the quiz file only and never showing the key.

## Major review

**Run:** bench/runs/c1-skills/TODO

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: TODO

TODO

#### Pedagogy

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

#### Overall quality

Rating: TODO

TODO

### Quiz

#### Difficulty

Rating: TODO

TODO

#### Coverage of the lesson's core

Rating: TODO

TODO

#### Wording and possible misreadings

Rating: TODO

TODO

#### Writing quality

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

### Feedback

#### Useful

Rating: TODO

TODO

#### Explains enough

Rating: TODO

TODO

#### Personalized to how I like things explained

Rating: TODO

TODO

### Tutor

#### Guardrails

Rating: TODO

TODO

#### Personalization

Rating: TODO

TODO

### Compared with the previous step

TODO

### What the next step should fix

TODO
