# Person Detection in Full-Motion Video (Web App)

This is a **browser-based app** for person detection/tracking in video using YOLO + ByteTrack.

## What you get
- Upload a video in your browser
- Detect only people (`classes=[0]`)
- Get a processed preview video
- Download the processed MP4

---

## If you are in Codex and don’t see a Download button

You’re right: Codex chat itself may not show a direct “download project” button.

Use this simple workaround:

1. Create a new empty repo on your GitHub account.
2. In your local Command Prompt (on your PC), create a folder (for example `person-fmv`).
3. Copy/paste the project files into that folder (`app.py`, `README.md`, `requirements.txt`, `run_windows.cmd`, etc.).
4. In that folder, run:

```bat
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<YOUR_USERNAME>/<YOUR_REPO>.git
git push -u origin main
```

After pushing, your files will be in GitHub, and you can always download them later with **Code -> Download ZIP**.

---

## Step -1: Download the project to your computer

Pick **one**:

### Option A (easiest): Download ZIP from GitHub
1. Open the repository page in your browser.
2. Click the green **Code** button.
3. Click **Download ZIP**.
4. In Downloads, right-click ZIP -> **Extract All...**.
5. Open the extracted folder.

### Option B: Clone with Git
Open Command Prompt and run:

```bat
git clone https://github.com/<YOUR_USERNAME>/<YOUR_REPO>.git
cd <YOUR_REPO>
```

---

## Step 0: Put your code on your own GitHub (if your repo is empty)

If your GitHub repo has no code yet, do this first.

### Method 1: Website upload (no Git needed)
1. Go to your empty GitHub repo page.
2. Click **uploading an existing file** (or **Add file** -> **Upload files**).
3. Drag the project files/folders into the page (including `app.py`, `README.md`, etc.).
4. Click **Commit changes**.

### Method 2: Command Prompt push (recommended)
1. Create an empty repo on GitHub (do **not** add README/license when asked).
2. Open Command Prompt in your local project folder.
3. Run:

```bat
git init
git add .
git commit -m "Initial commit: person detection web app"
git branch -M main
git remote add origin https://github.com/<YOUR_USERNAME>/<YOUR_REPO>.git
git push -u origin main
```

If push asks for password, use a **GitHub Personal Access Token (PAT)** instead of account password.

---

## Windows (Command Prompt) — easiest path to run app

You do **not** need GitHub to run locally, but after download/push you can launch like this.

### Step 1: Open Command Prompt in the project folder
- In File Explorer, open the folder containing `app.py`.
- Click the address bar, type `cmd`, press Enter.

### Step 2: Run launcher
```bat
run_windows.cmd
```

This script will:
1. Create `.venv` if missing
2. Install dependencies
3. Start the web app

### Step 3: Open browser
Go to:
- `http://localhost:8501`

### Step 4: Use app
1. Upload video (`.mp4`, `.mov`, `.avi`, `.mkv`)
2. Click **Run detection**
3. Download processed output

---

## Manual Windows commands (if needed)

```bat
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Then open `http://localhost:8501`.

---

## Notes
- First run downloads model weights.
- `yolo11n.pt` is fastest; larger models are more accurate but slower.
