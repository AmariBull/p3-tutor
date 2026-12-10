# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261210-013833-agent-architecture-m30-r1

**My thoughts:**

The first skill that should be reviewed is the quiz skill. In the previous rounds I had requsted that true and false questions be added to the review and the compormise was the use of 2 answer multiple choice questions however in the full run none of those kinds of questions were present. This skill requires a review and perfromance check.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: You wanted the quiz skill reviewed and checked, so a new quiz-reviewer subagent reads each draft quiz and key against a checklist built from your c1 review (plain wording that needs no decoding, the true/false, short-answer and multiple-choice mix, one defensible answer, no giveaways), and the quiz skill now drafts in drafts/, revises on its findings for at most two passes, and writes review-records/NNNN-quiz.md.

### Round 2

**Run:** bench/runs/_live/20261210-022845-agent-architecture-m30-r1

**My thoughts:**

The quiz review was successful, adding the 9-point checklist will make it so that in the future quizzes will be better organized the way the studnet needs them in order to learning. Also the item mix of questions optons improved as well as fewer permission denials during this run. Now moving on to the next skill that can be reviewed we can go over grading and ways that feedback on grades can be provided to the student so that they understand how their work is being graded.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: You wanted grade feedback that shows how your work is graded, so a new grade-reviewer subagent checks each draft against a checklist from your c1 review (every item's feedback says why it got its verdict, tied to what you wrote, partial credit explained, a fix for next time, a correct score), and the grade skill now drafts in drafts/, revises on its findings for at most two passes, and writes review-records/NNNN-sN-grade.md.

### Round 3

**Run:** bench/runs/_live/20261210-024058-agent-architecture-m30-r1

**My thoughts:**

This round has improved the grading criteria. Now the grades provided reasons behind thier scores and match them specifically to a key. It also takes the time to apply this to partial credit answers so that the student can have a reason behind why they recieved partial credit. Now moving on to the lesson reviewer, checking to see the word limit is still being applied to these lessons is important. We want to ensure that there is not any over generation occuring in these plans that are not whats requested by the student. Also a check over the total perfromance will be good as well.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: You wanted the lesson checked for its length so it does not overrun what was requested, and its overall performance checked, so a new lesson-reviewer subagent reviews each draft lesson in four separate sections (facts, pedagogy, alignment, and overall quality with a length check against 150 words per requested minute, flagging below 80% or above 120%), and the teach skill now drafts in drafts/, revises for at most two passes and writes review-records/NNNN-lesson.md.


## Major review

**Run:** bench/runs/c2-review/TODO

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

### Compared with the previous step

TODO

### What the next step should fix

TODO
