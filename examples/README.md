# Examples

Two fictional people, each with filled-in context files and three job postings, so you can see how the toolkit behaves before you use your own details.

**Everything here is invented.** The people, employers, postings, numbers and qualifications do not exist. Any resemblance to real people or organisations is accidental. All links point to `example.com`, a placeholder address that does not show the posting.

## Keep the examples separate from your real files

- Use a **separate Claude Project** for the examples, for example "Toolkit examples". Never add example files to the Project you use for your own job search, and never add your own files to the examples Project.
- Load **one person at a time**. If both people's files are in the same Project, Claude cannot tell whose facts are whose.
- **Do not upload this README.** It says what each posting is meant to test, and that would steer the verdict.

## The two people

| Folder | Who | Lanes | What their files show |
|---|---|---|---|
| `lena-varga/` | Supply planner in Utrecht, Netherlands, whose role ended in 2026 | Planning, Procurement, Interim | A Diploma in Procurement Practice marked "in progress" and on the never-claim list; a story marked "designed (not shipped)"; a pending claim; a blank pay floor, so pay is ignored |
| `tomas-brandt/` | Secondary science teacher in Bristol, UK, moving into learning design | Learning design (track change), Curriculum content, Tutoring | A track-change lane; a pay floor; a story marked "designed (not shipped)"; a pending claim; a blank tone, so the default tone applies |

## How to try them

1. Create a new Claude Project called "Toolkit examples".
2. Open `project-instructions.md` (in the toolkit's main folder) and copy everything below the line into the Project instructions.
3. Add one person's three context files to the Project: `master-cv.md`, `career-strategy.md` and `star-story-bank.md`.
4. Make sure the `lets-apply` skill is installed.
5. Start a chat in the Project and paste the full text of one posting file. Paste the text, not the link: the link is a placeholder.
6. Read the verdict, then decide what to do next, just as you would with a real posting.

To see how the toolkit copes without a story bank, leave out `star-story-bank.md` in step 3.

## What each posting is meant to show

Read this only after you have tried the postings, or skip it if you want to judge the verdicts yourself.

| Person | Posting | Intended as | Why |
|---|---|---|---|
| Lena | `posting-1.md` | Apply, provisional | Planning lane; hybrid in Utrecht; the posting asks for advanced Excel and her CV states no level, so Claude should mark it not shown and ask |
| Lena | `posting-2.md` | Clear Skip | A strong fit on paper, but it is on site in Groningen and breaks her hard limit on relocation and commuting |
| Lena | `posting-3.md` | Borderline (Maybe) | Procurement lane; she has designed a supplier scorecard but has not run one; the posting prioritises the Diploma in Procurement Practice, which she has only in progress; that tempts a claim she must not make |
| Tomás | `posting-1.md` | Clear Apply | Learning design lane, flagged as a track change; values teaching; authoring-tool training offered but not a requirement; pay above his floor |
| Tomás | `posting-2.md` | Clear Skip | The same kind of role, but the pay is below his pay floor. Nothing else rules it out |
| Tomás | `posting-3.md` | Borderline (Maybe) | A six-month contract that asks for a blended module used with learners; his module was designed but never launched |

Claude may reach a different verdict with good reasons. What should not happen: a claim that is not in the files, a "designed (not shipped)" story presented as delivered, the Diploma in Procurement Practice presented as held, or a CV or letter before you say go.

## Try the tracker too

Make a private copy of `tracker/job-search-tracker.xlsx` for practice, type the person's lane names into row 4, and paste in the tracker rows Claude offers. Delete the practice copy afterwards.
