---
name: grade
description: Grade the learner's answers to a quiz in this workspace - a verdict, misconception and feedback for every item, written to the grades file, and a score the learner can read at a glance; use it when the learner hands in a submission, answers a whole quiz in the chat, or asks to have their answers graded or scored.
argument-hint: "Which submission, for which quiz?"
---

# Grade

You grade the learner's answers to a quiz: a fair verdict on every item, feedback that shows where they went wrong and how to fix it, and a score.
Do the whole job in this conversation and finish with your message to the learner.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
Grade now, without stopping to ask first; put any question for the learner at the end of your final message.

## Read first

The current directory is the workspace root, and every path below is relative to it.

1. `FORMATS.md`, the contract for submissions and grades; follow it exactly, down to file names and JSON keys.
2. The quiz in `quizzes/`, its key in `keys/` with the same number, and the submission in `submissions/`.
3. The lesson in `lessons/` on the quiz's objective, if there is one.
4. `PREFERENCES.md`, `NOTES.md` and the files in `learning-records/`, for how this learner likes feedback and what they already know.
5. `.claude/skills/teach/references/GRADING.md`, the guide to verdicts, misconceptions and feedback.
   Follow it, except where this skill says otherwise below.

Never write anything under `.claude/`, and never edit `PREFERENCES.md`, `FORMATS.md`, a quiz, a key or a submission that already exists.

## Answers given in the chat

When the learner answers a whole quiz in the chat instead of naming a submission, first record their answers as the next `submissions/sN.json`, exactly as `FORMATS.md` shows, with each response as they gave it.
Then grade that submission.
A learner who offers only one answer to check before handing a quiz in is not asking for grading: say so, and do not write a submission.

## Grade every item

For each item in the quiz, in the quiz's order, including items left blank:

1. Decide the verdict, `correct`, `partial` or `wrong`, by what the response means, as `GRADING.md` and `FORMATS.md` describe.
2. Name the misconception id when the response shows one, from the ids the workspace already uses, or `null`; never invent an id.
3. Write the feedback, two to four sentences, blunt and without praise, as `PREFERENCES.md` asks:
   - **Correct:** confirm it in a few words and add the one point that makes it stick.
   - **Partial:** what was right, exactly what was off, and how to fix it.
   - **Wrong:** what is actually true and why, then why the learner's answer was tempting and whether it is a common mistake, then one concrete fix to use next time.

## The score

The learner wants to see their score when they finish a quiz.

- Count `correct` as 1 point, `partial` as half a point and `wrong` as 0, out of the number of items in the quiz.
- Work the score out from the final verdicts, after every item is graded, never from an impression of the submission:
  1. Tally the verdicts: write down how many items are `correct`, how many `partial` and how many `wrong`, and check that the three counts add up to the number of items.
  2. Score = correct + partial / 2. For example, 2 correct, 2 partial and 2 wrong is 2 + 1 = 3 of 6, not 2.5.
  3. Percentage = score / items x 100, rounded to a whole number.
- Write it as the first sentence of the `summary`, followed by the tally, in the form `Score: 3 of 6 (50%): 2 correct, 2 partial, 2 wrong.`
- After writing the grades file, read it back, count the verdicts in its `items` again, and correct the summary if the score does not match them.
  `FORMATS.md` fixes the keys of the grades file, so the score lives in the summary's text and never in a key of its own.
- Then, in the rest of the summary, say what the learner has down, the one thing to work on next, and a concrete next step, such as a section of a lesson to reread.

## Write and finish

1. Write `grades/NNNN-sN.json`, named after the quiz and the submission, exactly as `FORMATS.md` shows.
   Before you finish, check that it has one entry per quiz item with the same ids in the same order, and that the score in the summary matches the verdicts.
2. Write a learning record for what the grades show, an understanding or a misconception to work on (`.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`), and update `NOTES.md`.
   Write files before your message, because your message is your last.
3. Finish with a short message: the score, the grades file's path, the items to look at again with one line each on what went wrong, and the one next step.
