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

## 4. Create your Project in Claude

1. Open **Projects** and choose **+ New Project**. Name it, for example, "Job search". Free accounts can have up to five Projects.
2. Choose **Set project instructions**. Open `project-instructions.md`, copy everything **below the line**, paste it in and choose **Save instructions**.

## 5. Choose how to start

Choose one of three ways. You can begin with the quick start and build your files later.

### 5A. Quick start: try it first

For curious users who want to understand the workflow before committing.

1. Add your CV to the Project files.
2. Start a chat in the Project and paste the full text of one job posting. You can also paste a link; if Claude cannot read it, it will ask for the text.
3. Answer the few questions about your target roles and hard limits. Then say "lets apply" to see how Claude structures its verdict on the evaluated job posting.

This first verdict is provisional and has low confidence, because your strategy is not written down yet.

### 5B. Guided setup: build your context with Claude

For users who need help structuring their professional experience and goals. The guided interview is a beta.

1. Open `onboarding/strategy-interview.md`.
2. Start a new chat in your Project. Attach the three templates from `context` and your CV.
3. Copy the whole prompt in the box and send it.
4. Check each draft, correct it, and approve it only when it is true.
5. Claude gives each approved file as text and as a downloadable file. Keep each one under its original name: `master-cv.md`, `career-strategy.md` and, if you made one, `star-story-bank.md` (optional, but highly recommended).
6. Claude does not change the files in your Project. To update the Project, delete the old copy of each file from the Project's files, then add the new one. Do not keep both: a Project does not replace a file with the same name.

### 5C. Self-guided setup: build your own context

The best way to get the most from your Project is to give it as much of your own context as possible by filling in the three Project context files.

1. Open the `context` folder and download the templates: `master-cv.md`, `career-strategy.md` and `star-story-bank.md`.
2. Fill them in yourself. Keep the headings exactly as they are. Write only facts you can stand behind, and put anything unconfirmed under Pending claims in your Master CV. You can see examples of filled-in files in the `examples` folder. Do not upload those example files to your Project.
3. The Master CV and Career Strategy are needed. The STAR Story Bank is optional but highly recommended.
4. Add the finished files to your Project's files under their original names.
5. Go to step 7. With your files in place, Claude judges each posting against your own criteria and hard limits instead of giving a provisional first verdict.

## 7. Check a posting

1. Start a new chat in your Project and paste the full text of the job posting. You can also paste the job posting link; if Claude cannot read it, it will ask for the text.
2. Read the verdict and answer any question. The decision is yours: you can disagree with a Skip recommendation and choose Apply if you wish.
3. Say **go** when you want materials, such as CV tailoring ideas or a cover letter draft. You can also ask for more context about the company to prepare for an interview.
4. Check every line before you use it. Replace each `[VERIFY: ...]` mark with the true fact.

## 8. Track your decisions (optional)

1. There is no automatic tracker. The toolkit is built for smarter applying, to a smaller number of jobs that are the best fit for you, so a spreadsheet you fill in yourself is more than enough. Each chat where you evaluate a job posting can prepare a ready-to-copy row for the tracker.
2. Download `tracker/job-search-tracker.xlsx`. Import it into Google Sheets, or open it in Excel.
3. In the tracker, type your lane names, exactly as in `career-strategy.md`, in the pale yellow cells of row 4 (up to six). If you have only one lane, type only that one and leave the others empty.
4. After you tell Claude your decision on an evaluated job posting, ask for the tracker row and paste it into the first empty line from row 10.
5. Fill in the application date only after you have submitted.

## Keep your files current

Claude is instructed not to rely on memory of past chats. When something changes, update your file, delete the old copy from the Project's files and add the new one.
