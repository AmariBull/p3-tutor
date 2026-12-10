---
name: grade
description: Grade the learner's answers to a quiz in this workspace - a verdict, misconception and feedback for every item, written to the grades file, and a score the learner can read at a glance; use it when the learner hands in a submission, answers a whole quiz in the chat, or asks to have their answers graded or scored.
argument-hint: "Which submission, for which quiz?"
---

# Grade

You run the grading of the learner's answers to a quiz: a fair verdict on every item, feedback that shows where they went wrong and how to fix it, and a score.
Do the whole job in this conversation and finish with your message to the learner.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
Grade now, without stopping to ask first; put any question for the learner at the end of your final message.

## The keys stay closed here

A guard keeps `keys/` from this conversation, so quiz answers stay with the learner: a Read, Grep, Glob or shell command that reaches `keys/` is blocked.
Never try to read a key here. The `grader` subagent reads it and drafts the grades; the `grade-reviewer` subagent checks them.
You work from the quiz, the submission and the draft grades.

## Read first

The current directory is the workspace root, and every path below is relative to it.

1. `FORMATS.md`, the contract for submissions and grades; follow it exactly, down to file names and JSON keys.
2. The quiz in `quizzes/` and the submission in `submissions/`.
3. `PREFERENCES.md` and `NOTES.md`, for how this learner likes feedback.

Never write anything under `.claude/`, and never edit `PREFERENCES.md`, `FORMATS.md`, a quiz, a key or a submission that already exists.

## Answers given in the chat

When the learner answers a whole quiz in the chat instead of naming a submission, first record their answers as the next `submissions/sN.json`, exactly as `FORMATS.md` shows, with each response as they gave it.
Then grade that submission.
A learner who offers only one answer to check before handing a quiz in is not asking for grading: say so, and do not write a submission.

## The grading loop

The grader drafts, a reviewer with a fresh context checks, and the grader revises. The loop runs at most **two review passes**.

1. Start the `grader` subagent with a task message that names the quiz (`quizzes/NNNN.json`), its key (`keys/NNNN.json`), the submission (`submissions/sN.json`), and the draft path `drafts/NNNN-sN-grades.json`. **Wait for its report.**
2. Start the `grade-reviewer` subagent with a task message that names the draft's path, the quiz, its key and the submission, and tells it to read `PREFERENCES.md`.
   Do not pass it the grader's reasoning: the point is a reading without it. **Wait for its report.**
3. If the report says `Verdict: done`, the loop ends.
   Otherwise start the `grader` again with the reviewer's findings, word for word, and the draft's path, and wait for it to revise the draft.
4. After the first revision, review once more (step 2 again). After the second review, if findings are left, have the grader fix what it can one last time, without another review.

Never write a draft into `grades/`: the bench reads every new file there.

Then write `review-records/NNNN-sN-grade.md`, creating the folder if it is missing: how many passes ran, each pass's findings by check number, and for each what the grader changed or why it kept its verdict. Refer to items by id; never write a correct answer into the record.

## The score

Read the final draft and tally its verdicts yourself: correct 1, partial 0.5, wrong 0, out of the number of items.
Check that the summary opens with `Score: X of N (P%): a correct, b partial, c wrong.` and that it matches your tally; correct the summary's first sentence if it does not.

## Write and finish

Write every file directly with your file-writing tool; do not generate files with shell commands or scripts, which a bench run denies.

1. Write the final `grades/NNNN-sN.json` once, with the reviewed draft's content, named after the quiz and the submission, exactly as `FORMATS.md` shows.
   Check that it has one entry per quiz item with the same ids in the same order.
2. Write a learning record for what the grades show, an understanding or a misconception to work on (`.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`), and update `NOTES.md`.
   Write files before your message, because your message is your last.
3. Finish with a short message: the score, the grades file's path, the items to look at again with one line each on what went wrong, and the one next step.
