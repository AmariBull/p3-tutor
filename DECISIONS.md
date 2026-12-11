# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

The change to the quiz skill is what made the biggest difference to me. I know this because the difference in Round 2 and Round 3 showed how the changes I requested for the quiz to include true/fase questions was taken into account. However what was interesting to me was that in the final run the new quiz that was generated did not include any of the new questions I had requested.
---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

The review loop that earned its cost the most was lessons. It was the second highest increase in tokens at 2.5 times, however the improvement could be seen in the product that was produced. The information appears to be much more digestable and it being the reviewer it the second most passes shows its perfromance as well. The loop that did not earn its cost was the quiz, it had smallest increase of 2.2 times the previous, however it still had issues with abiguity in its questions that could lead a student to be confused.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

Splitting the teach job did improve the quality of the content that was being produced. However on caveat to that was that the cost of the runs and time it took to complete them increased as well making it difficult to stay under the usage limit claude has.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

Final kept each of the components that were implemented in the previous runs. The rule that was used to decide this was to identify the way each of the components performed against the lesson topic that it has not seen before. That way I could measure the performance on each and not have to do so without knowing what the outcome could be.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

I did not complete the ablation because of time and token constraints. I understand that this leaves the experiment and its comparison with final unfinished, and I accept the associated point deduction rather than presenting results I did not measure.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

In the blind comparison, I preferred final for teach, baseline for quiz, final for grade, and final for tutor; the tally was 4/5. This partly agreed with my open reviews, which had favored final. Where the results differed, I think it may have been because of the increase in subagents added, since I did not remove any of the components as a way to test the performance on the unforseen topic.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

On the test topic, final partially outperform c0-baseline, and the improvement was smaller than it was on the shared topic. The final output produced quality content but a 4/6 on the quiz, while the c0-baseline output had good content and a 6/6 on the quiz result. This suggests that in terms of lesson, tutor, and grade quality the two configurations performed about the same which is not wha tI had expected.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

After independently labeling the ten items, I agreed with the judge on 8 out of 10. One disagreement was the lessons pegagory, which I think happened because the judge deteremined that the lesson had a good flow where as I believe that it did not improve as much as expected from the last run.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

No stretch. I did not complete the stretch task because of time and token constraints, and I accept the associated point deduction.
