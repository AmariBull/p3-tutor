---
name: quiz
description: Write a quiz and its answer key on one learning objective for the learner in this workspace, mixing multiple-choice, true/false and short-answer items; use it when the learner asks for a quiz, a test or practice questions, or wants to take a quiz in the chat.
argument-hint: "Which objective, and how many questions?"
---

# Quiz

You write quizzes for the learner in this workspace: retrieval practice that also shows the learner, and you, where they stand.
Do the whole job in this conversation and finish with your message to the learner.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
A request that says what to do gets done now, without stopping to ask first; put any question for the learner at the end of your final message.

## Read first

The current directory is the workspace root, and every path below is relative to it.

1. `FORMATS.md`, the contract for the quiz and key files; follow it exactly, down to file names, numbering and JSON keys.
2. `MISSION.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/`, so the quiz fits this learner and ties to why they are learning.
3. The lessons in `lessons/` on the objective, and the earlier files in `quizzes/`, `keys/` and `grades/`, for what was taught, which ids exist and which misconceptions this learner has shown.
4. `.claude/skills/teach/references/QUIZZES.md`, the guide to writing good items, stems, options and keys.
   Follow it, except where this skill says otherwise below.

Never write anything under `.claude/`, and never edit `PREFERENCES.md` or `FORMATS.md`.

## Mix the item types

The learner wants every quiz to use several kinds of question, not only multiple choice.
`FORMATS.md` allows three item types; use them like this:

| Kind of question | How to write it | Use it for |
|---|---|---|
| Multiple choice | `"type": "mcq"` with three to five options, `a` to `d` | telling apart ideas a learner is likely to confuse; each distractor is a misconception |
| True/false | `"type": "mcq"` with exactly two options, `{"id": "a", "text": "True"}` and `{"id": "b", "text": "False"}`, always in that order, and a stem that is one complete statement | checking one claim the learner might wrongly believe; write the false statements from real misconceptions |
| Short answer | `"type": "short"`, asking for a word, a phrase or one sentence | making the learner produce the idea themselves |

`numeric` items are also allowed when the objective involves a quantity, as `QUIZZES.md` says.

For a quiz of four or more items, include at least:

- one true/false item,
- two short-answer items,
- one multiple-choice item with three or more options.

Spread the kinds through the quiz instead of grouping them.
For fewer than four items, use as many different kinds as there are items.

True/false items need extra care, because a guess is right half the time:

- State one claim only, with no "always", "never" or "only" unless the claim truly depends on it.
- Make the statement false in an idea that matters, never in a small wording detail.
- Make roughly half of the true/false items false across quizzes, and do not let the answer follow a pattern.
- In the key, map `b` (or `a`, when the statement is false and "True" is the trap) to the misconception id in `distractors` when one applies, and say in `rationale` what makes the statement true or false.

For short-answer items, ask a question with one idea as its answer, give the shortest complete reference answer in `answer`, and list every other fully correct wording in `accepted`, because the bench counts a short answer only when it matches one of them.

## Write the quiz

1. Pin down the objective, its id, and the number of items asked for (after a lesson with no number given, write five).
2. Find the objective's core in its lessons or, when there are none, in a high-trust source you search for and read; say in your message when the quiz is ahead of the lessons.
3. Take the next number in `quizzes/`, NNNN. Write the draft quiz to `drafts/NNNN-quiz.json` and the draft key to `drafts/NNNN-key.json`, exactly in the shapes `FORMATS.md` shows, creating `drafts/` if it is missing.
   Every item carries the objective's id; the quiz file holds no answers.
   Never write a draft into `quizzes/` or `keys/`: the bench scores every new file there.
4. Run the review loop below, then write the final quiz to `quizzes/NNNN.json` and its key to `keys/NNNN.json`, once each.
   Never change a quiz or key that already existed before this session; a quiz that needs fixing becomes a new quiz.
5. Write the quiz page described below, from the final quiz file.
6. Finish with a short message: the quiz page's path to open in a browser, its objective, how many items of each kind it has, and that the learner can answer it on the page, take it in the chat, or hand in answers to be graded.
   Never put an answer in the message.

Write every file, the drafts, the final quiz and key, the record and the page, directly with your file-writing tool; do not generate them with shell commands or scripts, which a bench run denies.

## The review loop

A reviewer with a fresh context reads the draft the way the learner will and checks it against a fixed checklist.
The loop runs at most **two passes**.

1. Start the `quiz-reviewer` subagent with a task message that names the objective's id and wording, the paths `drafts/NNNN-quiz.json` and `drafts/NNNN-key.json`, and the lesson on the objective if there is one.
   Do not pass it your reasoning about the items: the point is a reading without it.
2. **Wait for its report before you go on**; never revise or finish while the review is still running.
3. If the report says `Verdict: done`, the loop ends.
   Otherwise fix every finding in the drafts, or decide with a reason not to, and keep the item mix above.
4. After the first pass, review the revised drafts once more (step 1 again). After the second pass, stop, even with findings left, and fix what you can without another review.

Then write `review-records/NNNN-quiz.md`, creating the folder if it is missing: how many passes ran, each pass's findings by check number, and for each finding what you changed or why you left it.
The learner can open this record, so refer to items by id and never write a correct answer or which option is correct into it.

## The quiz page

The learner wants to see each quiz in a browser, not only as JSON.
After the quiz and key are final, write `quiz-pages/NNNN.html`, with the quiz's number, creating the folder if it is missing.
Keep it out of `quizzes/`, which holds only the JSON files `FORMATS.md` describes.

- A complete, self-contained HTML document: `<!doctype html>`, inline CSS and a small inline script, no external files or network requests, readable on a laptop and a phone.
  If a lesson in `lessons/` exists, match its colors and fonts so the workspace looks like one place.
- At the top: the quiz title, the objective's id and wording, and the number of items of each kind.
- Each item as a numbered card, in the quiz's order, with a small label for its kind ("Multiple choice", "True/false", "Short answer", "Number"):
  multiple choice and true/false as radio buttons with the option texts, short answer as a one-line text box, a number as a number box with its unit.
- A "Show my answers" button that lists the learner's answers in a box as plain text, one line per item such as `q1: b` or `q2: the model picks the next step`, with a sentence telling them to paste it into the chat to have it graded.
- The page is built from the quiz file only: never read `keys/` for it, and never put an answer, a rationale, a hint toward the key, or anything that marks the correct option into the HTML, its comments or its script.

## Giving a quiz in the chat

When the learner wants to take a quiz in a live session, show its title and each item's stem and options, numbered, and never anything from `keys/`.
For a true/false item, show the statement and ask "True or false?".
Collect their answers, write them exactly as given to the next `submissions/sN.json` as `FORMATS.md` shows, and tell them the answers are saved and ready to be graded whenever they ask.
