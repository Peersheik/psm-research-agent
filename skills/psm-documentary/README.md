# /psm-documentary — run the whole pipeline with one command

The conductor. It runs the three stage skills in order, stops at the two team decisions, and keeps the projects board current.

```
/psm-documentary Pongal 2027         start (or continue) a video on a topic
/psm-documentary continue pongal-2027 resume where it stopped
/psm-documentary status               show all projects and what's next
```

Flow: **ideation** → *team picks an angle* → **research** → (angle dead? back to ideation) → **script** → *team approves the story* → **verify** → ready to record.

Every stage has an independent monitor agent. Every stage writes a `STATUS.md`, so a run can stop at any point and continue later — on the same machine or another teammate's.

Files it reads and updates: `<root>/PROJECTS.md` (the board) and `<root>/RESEARCH/LIBRARY.md` (what we've already researched and what is NOT PROVEN).
