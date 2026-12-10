# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:**  bench/runs/c2-review/20261210-030626-agent-architecture-m30-r1

**My thoughts:**

The first pipeline role I would like to implement is the visual designer. Seeing as to how visuals are important to the way I learn and consume information I want to see the way this subagent is able to improve the current process using figures and diagrams as inline SVG or files under assets/, nothing loaded from the web, since a lesson must be self-contained.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/visual-designer.md, tutor/.claude/skills/teach/SKILL.md
- Why: You wanted a visual designer because visuals are how you learn best, so a new visual-designer subagent reads the draft lesson and draws three to five figures and diagrams as self-contained SVG files in drafts/figures/, with a note on where each goes, and the teach skill now places them inline in the draft, before the lesson review loop, so nothing is loaded from the web.

### Round 2

**Run:** bench/runs/_live/20261210-034814-agent-architecture-m30-r1

**My thoughts:**

The addition of the visual designer is a positive improvement, it increases the time a bit closer to the 30 minute but still does not go over it. All of the links work and the SVG is added as inline figures which is nice. Now I would like to add a second subagent focused on finding references and citing them within the lessons. This way the student can access the origins that the agents are getting their information from as way of getting a source for the work.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/references-finder.md, tutor/.claude/skills/teach/SKILL.md
- Why: You wanted a subagent that finds references and cites them in the lesson, so a new references-finder subagent picks the draft's key claims, finds a high-trust source for each, reads it before citing, and writes drafts/NNNN-sources.md with links, supporting passages, corrections and unsupported claims, and the teach skill now adds numbered citations, a References section and the corrections to the draft before the lesson review loop.


## Major review

**Run:** bench/runs/c3-split/20261210-054017-agent-architecture-m30-r1. 

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 4

TODO

#### Pedagogy

Rating: 4

TODO

#### Alignment with the learning goal

Rating: 4

TODO

#### Overall quality

Rating: 4

TODO

### Compared with the previous step

Compared to the previous step there were major advancements made in the presentation of the work. Now the figures and diagrams that are being used look much more sychronized with the contect that is being taught. This in conjunction with the references give a certain level of security to the student whike they use the lessons. Based on the previous run, the teach facts remained at 1.00 which means that all the facts remained present and correct. The length ratio increased from 0.75 to 0.83 so the lesson length increased once again but has not gon over the limit.

### What the next step should fix

The next step should include revisions to the cheatsheet, if time allows a final review can allo the cheatsheet to be impoved a bit more to be useful for guiding the student towards answers in the quiz and recapping content taught in the lesson.
