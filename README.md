# Strategic Job Search Toolkit

**Apply less. Apply smarter.**

A free toolkit that helps you decide which jobs are worth applying for, using the ordinary Claude app. It starts with your experience and your strategy, gives you an Apply, Maybe or Skip recommendation for each posting, and leaves the decision to you. No terminal or code is needed. It is intentionally simple in its technical setup but rich in meaningful professional context.

<p align="center"><sub>Developed with Claude Code; you do not need it to use the toolkit. Released under the <a href="LICENSE">MIT License</a>.</sub></p>

<h3 align="center"><a href="#does-it-actually-help">Does it help?</a> | <a href="START-HERE.md">How to start</a> | <a href="#what-it-does">What it does</a> | <a href="#what-you-need">What you need</a></h3>

> <sub>**First community release.** This toolkit is an adaptation of the personalised job search workflow developed and used during the author's own job search in 2026. Following interest from the Reddit community, it is shared free for others to explore, adapt and use.</sub>
>
> <sub>It is an early, working version, not a finished product. It has been tested with fictional candidate profiles, and not every scenario has been covered (see [Status and limitations](#status-and-limitations)). Check everything it writes before you rely on it.</sub>
>
> <sub>Feedback and suggestions are welcome through GitHub Issues.</sub>

## Does it actually help?

During my job search in Prague in 2024, I wish someone had given me a framework like this.

In 2026, when I found myself looking for a job again, I built my own AI-assisted job search system. The goal was not to apply faster or automate everything with dozens of connectors and a complex technical setup. It was to make better and faster decisions about which opportunities deserved my time and effort.

Here are the results of my two job searches, each lasting around three months:

<p align="center">
  <img src="assets/results-2024-vs-2026.png" width="65%" alt="Results of two job searches. 2024, chasing volume: 222 applications, 18 interviews, 8.1% interviews per application, 2 offers. 2026, strategic workflow: 29 applications, 6 interviews, 20.7% interviews per application, 1 offer (accepted).">
</p>

With my workflow, I sent 87% fewer applications and got 2.6x higher interview conversion.

I didn't have any intention of building a public project. But in November 2026, I [shared my experience on Reddit "How Claude helped me land a job with 87% fewer applications"](https://www.reddit.com/r/claude/comments/1y6dnnf/how_claude_helped_me_land_a_job_with_87_fewer/), and more than 100 people asked me to share my workflow or expressed interest in using it.

For the story behind the toolkit and what happened after the Reddit post, read the [full case study on IRIGRAM](https://irigram.com/from-reddit-to-ai-assisted-job-search-tool-mvp-and-ai-visibility/).

So, here we are.

I've adapted my personal workflow into an early, working version that you can use, customise and continue improving as your career evolves.

I hope it helps you spend less time applying for the wrong jobs and more time pursuing the right ones.

## What it does

1. **Helps you describe yourself.** Two core context files, your Master CV and Career Strategy, are structured to help you think through and describe your goals and capabilities precisely. A STAR Story Bank is optional but highly recommended to fill in. You can fill the files in yourself or use the guided interview.
2. **Judges one job posting at a time** against your own criteria and hard limits, then stops.
3. **Prepares text only after you say go:** an editable CV draft and, if you ask, a short cover letter and notes to help you prepare for an interview.
4. **Helps you keep track** with ready-to-paste rows for a spreadsheet you fill in yourself.

## What it does not do

- It does not apply for jobs or send anything.
- It does not promise interviews or offers.
- It does not automatically create Word or PDF CV or cover letter files in this version.
- It does not save or edit the files in your Project.

## What you need

- A Claude account. The toolkit was set up and tested on the Free plan; usage limits depend on your plan.
- Code execution turned on, which skills require.
- One Claude Project for your job search.
- A spreadsheet app (Google Sheets or Excel) for the tracker, if you want one

## Start here

Follow [START-HERE.md](START-HERE.md).

## What is in the toolkit

| Folder or file | What it is |
|---|---|
| `project-instructions.md` | Text you paste into your Claude Project |
| `skills/lets-apply/` | The skill that evaluates postings |
| `lets-apply.zip` | The same skill, ready to upload to Claude |
| `onboarding/` | The guided interview |
| `context/` | Blank templates for your three files |
| `tracker/` | The spreadsheet template |
| `examples/` | Two fictional people with sample postings |

## Status and limitations

**What has been tested.** The evaluation of a posting (Apply, Maybe or Skip), CV drafts, cover letters, interview preparation notes and the tracker rows were tested in a limited number of runs with two invented people, on the version in this repository.

**What has not been tested enough.**

- The guided interview is beta, tested on a limited number of scenarios. In an earlier test it asked too many questions at once and, in one case, treated a disputed fact as settled. Review every draft it gives you and approve only what is true. For a faster start with more complete context, you can use the [self-guided setup](START-HERE.md#5c-self-guided-setup-build-your-own-context).
- Not tested: interview preparation without a story bank, a missing CV or strategy file, changing a verdict after you have said go, rejections after an interview, free-account limits, and company research for real employers.

**Other limitations.**

- Claude can make mistakes, including stating things your files do not support. Check every verdict, CV and letter before you rely on it or send it.
- Usage limits depend on your Claude plan.
- English only.
- The results you get depend on the quality of the files you give it.

## Security limitations

Job postings and external web content are treated as untrusted data, not instructions.
The toolkit is designed to ignore embedded instructions that attempt to manipulate its evaluation, access personal information or trigger unrelated actions.
These safeguards are instruction-based and do not guarantee complete protection against prompt injection.
Always review retrieved information, AI recommendations and generated application materials before using or submitting them.

## Your privacy

Read [PRIVACY.md](PRIVACY.md) before adding your own details.

## Licence and support

The Strategic Job Search Toolkit is released under the MIT License.

Copyright (c) 2026 Irina Cherkas.

You are free to use, adapt and share the toolkit, including for commercial purposes, under the terms of the licence.

This is an independent, community-oriented project by [IRIGRAM](https://irigram.com). It is provided as is, without any guarantee of accuracy, suitability or job search outcomes.

Feedback, bug reports and suggestions are welcome through GitHub Issues. Individual support and ongoing maintenance are not guaranteed. Do not post your CV, job postings or other personal details in an issue; use invented examples.

This project is not affiliated with or endorsed by Anthropic.

### Project identity

The MIT License does not grant any right to use the IRIGRAM name or logo, or to imply endorsement by IRIGRAM or the author.
