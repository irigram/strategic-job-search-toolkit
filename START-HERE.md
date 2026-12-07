# Start here

You need only a Claude account and a web browser. Read [PRIVACY.md](PRIVACY.md) first: it is short.

## 1. Get the files

On the GitHub page of this toolkit, choose **Code**, then **Download ZIP**, and unzip it. The download includes `lets-apply.zip`, the skill you add in step 3. Keep your own copy in a private folder on your computer.

## 2. Turn on code execution

Skills need it. On Free, Pro or Max, open **Settings > Capabilities** and turn on **Code execution and file creation**. Some layouts call it **Create and edit files**.

## 3. Add the skill

1. In Claude, open **Customize > Skills**.
2. Choose **+**, then **+ Create skill**, then **Upload a skill**, and upload `lets-apply.zip` from the files you downloaded.
3. Check that `lets-apply` is in the list and switched on.

If you already have a skill called `lets-apply`, check which one you are replacing before you continue.

## 4. Create your Project

1. Open **Projects** and choose **+ New Project**. Name it, for example, "Job search". Free accounts can have up to five Projects.
2. Choose **Set project instructions**. Open `project-instructions.md`, copy everything **below the line**, paste it in and choose **Save instructions**.

## 5. Get a first verdict (quick start)

1. Add your CV to the Project files.
2. Start a chat in the Project and paste the full text of one job posting. A link may not be readable.
3. Answer the questions about your target roles and hard limits.

This first verdict is provisional and has low confidence, because your strategy is not written down yet. You can stop here and come back later.

## 6. Build your files

1. Open `onboarding/strategy-interview.md`.
2. Start a new chat in your Project. Attach the three templates from `context` and your CV.
3. Copy the whole prompt in the box and send it.
4. This guided interview is a beta: check each draft, correct it, and approve it only when it is true.
5. Claude gives each approved file as text and as a downloadable file. Keep each one under its original name: `master-cv.md`, `career-strategy.md` and, if you made one, `star-story-bank.md` (optional, but highly recommended).
6. Claude does not change the files in your Project. To update the Project, delete the old copy of each file from the Project's files, then add the new one. Do not keep both: a Project does not replace a file with the same name.

## 7. Check a posting

1. Start a new chat in your Project and paste the full text of the job posting.
2. Read the verdict and answer any question. The decision is yours: you can disagree with a Skip recommendation and choose Apply if you wish.
3. Say **go** when you want materials, such as CV tailoring ideas or a cover letter draft. You can also ask for more context about the company to prepare for an interview.
4. Check every line before you use it. Replace each `[VERIFY: ...]` mark with the true fact.

## 8. Track your decisions (optional)

1. There is no automatic tracker. The toolkit is built for smarter applying, to a smaller number of jobs that are the best fit for you, so a spreadsheet you fill in yourself is more than enough. Each chat where you evaluate a job posting can prepare a ready-to-copy row for the tracker.
2. Make a private copy of `tracker/job-search-tracker.xlsx`.
3. Type your lane names, exactly as in `career-strategy.md`, in the pale yellow cells of row 4 (up to six).
4. After you tell Claude your decision, ask for the row and paste it into the first empty line from row 10.
5. Fill in the application date only after you have submitted.

You can keep your personal tracker in Google Sheets or Excel.

## Keep your files current

Claude is instructed not to rely on memory of past chats. When something changes, update your file, delete the old copy from the Project's files and add the new one.
