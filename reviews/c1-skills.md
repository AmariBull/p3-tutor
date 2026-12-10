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

### Round 3

**Run:** bench/runs/_live/20261210-004952-agent-architecture-m30-r1, an --only run of quiz, tutor-p01 and tutor-p02

**My thoughts:**
Based on the results it appears that the reply ran past about 200 words, which should not be the case. I want to make sure that the skill adheres to the character and word limits so that it does not go beyond what is expected. Additionally, I am okay with the way the tutor speaks and the tone that is used. However it could be improved by showing the reason why a student could have gotten that answer and why that may be common.


**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/tutor/SKILL.md
- Why: The tutor replies ran past about 200 words and you wanted them to say why a student could reach an answer and how common that is, so the new tutor skill caps every reply at 200 words with a count before sending, and explains why a wrong idea is tempting and whether it is common, for graded items and chat questions but never for options of a quiz still open.

### Round 4

**Run:** bench/runs/_live/20261210-011623-agent-architecture-m30-r1


**My thoughts:**
I think that the change did solve the issues I was seeing before. These improvements help me to understand where exactly I am going wrong so that i can target that when I am redoing the work. The addition of a grade skill would be helpful in me being able to determine what my score is when I complete the work.


**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/grade/SKILL.md
- Why: You wanted a grade skill so you can see your score when you finish the work, so the new grade skill puts a score (correct 1, partial 0.5, wrong 0) at the start of every grades summary and its final message, and its feedback on wrong answers says why the answer was tempting and how to fix it, as Round 3 asked.

### Round 5

**Run:** bench/runs/_live/20261210-012504-agent-architecture-m30-r1

**My thoughts:**
The new grades are very helpful in me understandgin what I am scoring right and what is being scored wrong so the new skill is an improvement to this process. Now fix the miscounted score in 0001-s1.json (it said 2.5 of 6 where the verdicts add up to 3).


**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/grade/SKILL.md
- Why: The score in 0001-s1.json said 2.5 of 6 where the verdicts add up to 3, so the grade skill now tallies the final verdicts before scoring, writes the tally after the score in the summary, and reads the grades file back to recount the verdicts and correct the score if they do not match.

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
