# Components

One entry for every skill and every subagent you built, from `c1-skills` to `final`, including the ones you dropped, even one you took out again before any snapshot.
The heading is the skill's folder name or the subagent's `name` from its frontmatter, and `reviews/README.md` says what each field holds.
Replace the empty entry at the bottom with your first component, and copy it for each one after that.
Claude Code may fill in Kind, Step added, and With and without; Purpose, Review and Kept in final are yours.

<!--
An example of a finished entry:

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: My c1 review found two quiz items that could be read two ways (q2 and q4) and one whose correct option repeated the stem; a reviewer with a fresh context reads the draft the way a learner will, which the quiz skill writing its own items cannot do, so it is a subagent and not a step in the skill.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Without it, q2 asked which design "is better" with no criterion; with it, every stem names its criterion and the reviewer's record shows two items flagged and fixed in one pass, for about 0.6M more tokens per quiz, which I think a quiz is worth, because a misread item teaches the wrong thing.
- Kept in final: yes
-->

### quiz

- Kind: skill
- Step added: c1-skills
- Purpose: A way of testing what the student learned from the lesson and tutoring that was provided. So they can get concrete feedback as to how they are doing on the topic being taught.
- With and without: reviews/c1-skills.md, Round 1 (without) and Round 2 (with)
- Review: Performed well in the first full run however did not implement all the changes I had requested.
- Kept in final: TODO

### tutor

- Kind: skill
- Step added: c1-skills
- Purpose: Needed in order to be a form of practice for the student learning the information being taugh by /teach.
- With and without: reviews/c1-skills.md, Round 3 (without) and Round 4 (with)
- Review: Was a good source in the first full run so it was helpful in preping the student before taking the quiz.
- Kept in final: TODO

### grade

- Kind: skill
- Step added: c1-skills
- Purpose: Grades the work produced by the student so that they can have a form of feedback as to what they are getting right or wrong through their work.
- With and without: reviews/c1-skills.md, Round 4 (without) and Round 5 (with)
- Review: Was able to provide the results of how the student was perfroming however did not give much of an explanation as to why they were receving the scores they recieved.
- Kept in final: TODO

### teach

- Kind: skill
- Step added: c1-skills
- Purpose: Applied as a base skill used to create the lessons that are used to educate the student. Which can then be applied towards the tutor, quiz, and grade skills.
- With and without: no round rewrote it: teach ships in c0-baseline and is unchanged in configs/c1-skills/, so there is no with-and-without round; the baseline runs in bench/runs/c0-baseline/ show it as shipped
- Review: TODO
- Kept in final: TODO

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: TODO

### grade-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 2 (without) and Round 3 (with)
- Review: TODO
- Kept in final: TODO

### lesson-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 3 (without) and the c2-review full run (with)
- Review: TODO
- Kept in final: TODO

### visual-designer

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: TODO

### references-finder

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 2 (without) and the c3-split full run (with)
- Review: TODO
- Kept in final: TODO

### grader

- Kind: subagent
- Step added: final
- Purpose: TODO
- With and without: TODO
- Review: TODO
- Kept in final: TODO
