# ▶ ChannelFinder — YouTube Channel Discovery App

A clean, fast Streamlit app that lets you search for the best YouTube channels
on any topic using the YouTube Data API v3.

---

## 📸 Features

- 🔍 Search any topic (AI, Finance, Python, Marketing, etc.)
- 📺 Displays channel name, description, thumbnail, and direct link
- 🎨 Sleek dark-themed UI built with Streamlit
- 🔒 API key handled safely via environment variable or Streamlit secrets

---

## 🗂 Project Structure

```
youtube-channel-finder/
├── app.py                         ← Main Streamlit application
├── requirements.txt               ← Python libraries needed
├── .gitignore                     ← Files Git should ignore (incl. secrets)
├── .streamlit/
│   └── secrets.toml.example       ← Template for storing your API key safely
└── README.md                      ← This file
```

---

## ⚙️ Setup Instructions (Step by Step)

### Step 1 — Get a YouTube Data API Key

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Sign in with your Google account
3. Click **"Create Project"** → give it any name → click **Create**
4. In the left menu go to **APIs & Services → Library**
5. Search for **"YouTube Data API v3"** and click **Enable**
6. Go to **APIs & Services → Credentials**
7. Click **"+ Create Credentials" → API Key**
8. Copy the key that appears — you'll need it shortly

---

### Step 2 — Install Python

If you don't have Python installed:
- Download from [python.org](https://www.python.org/downloads/)
- Choose version **3.10 or higher**
- During install, check ✅ **"Add Python to PATH"**

Verify it works by opening a terminal and typing:
```bash
python --version
```

---

### Step 3 — Download or Clone the Project

**Option A — Clone with Git (recommended):**
```bash
git clone https://github.com/YOUR_USERNAME/youtube-channel-finder.git
cd youtube-channel-finder
```

**Option B — Download ZIP:**
- Click the green **Code** button on GitHub → **Download ZIP**
- Unzip it → open a terminal inside the folder

---

### Step 4 — Create a Virtual Environment

A virtual environment keeps this project's libraries separate from the rest of your computer.

```bash
# Create the environment
python -m venv venv

# Activate it (Mac/Linux)
source venv/bin/activate

# Activate it (Windows)
venv\Scripts\activate
```

You'll see `(venv)` appear at the start of your terminal line — that means it's active.

---

### Step 5 — Install Required Libraries

```bash
pip install -r requirements.txt
```

This installs Streamlit and Requests.

---

### Step 6 — Add Your API Key

**Option A — Streamlit secrets file (recommended for local use):**

1. Inside the project folder, open the `.streamlit/` folder
2. Copy `secrets.toml.example` and rename the copy to `secrets.toml`
3. Open `secrets.toml` and replace `YOUR_API_KEY_HERE` with your real key:
   ```toml
   YOUTUBE_API_KEY = "AIzaSy..."
   ```

Then update `app.py` line 35 to read from secrets:
```python
API_KEY = st.secrets.get("YOUTUBE_API_KEY", "")
```

**Option B — Environment variable (simple):**

Mac/Linux:
```bash
export YOUTUBE_API_KEY="AIzaSy..."
```

Windows (Command Prompt):
```cmd
set YOUTUBE_API_KEY=AIzaSy...
```

**Option C — Paste in the app (quickest for testing):**

Just paste your key directly into the text box that appears in the app when no key is found. Do NOT commit this to GitHub.

---

### Step 7 — Run the App

```bash
streamlit run app.py
```

Your browser will automatically open to `http://localhost:8501` 🎉

---

## 🚀 Push to GitHub

### First time setup:

```bash
# 1. Initialise Git in the project folder
git init

# 2. Stage all files
git add .

# 3. Make your first commit
git commit -m "Initial commit: YouTube Channel Finder"

# 4. Create a new repo on github.com (click + → New repository)
#    Copy the repo URL, then:
git remote add origin https://github.com/YOUR_USERNAME/youtube-channel-finder.git

# 5. Push
git push -u origin main
```

### After making changes:

```bash
git add .
git commit -m "Brief description of what you changed"
git push
```

---

## 💡 Future Improvements

Here are ideas to level up the app in later versions:

| Idea | How |
|---|---|
| **Subscriber count** | Use the `channels.list` endpoint with `part=statistics` |
| **Sort by subscribers** | Fetch stats, sort the list in Python before displaying |
| **Video previews** | Use `search.list` with `type=video` for each channel |
| **Filters** | Add dropdowns for language, country, or channel age |
| **Pagination** | Use `nextPageToken` from the API to load more results |
| **Favourites** | Save channels to a local JSON file or SQLite database |
| **Deploy online** | Host free on [Streamlit Community Cloud](https://streamlit.io/cloud) |

---

## 🔒 Security Reminder

- **Never** commit your real API key to GitHub
- `.streamlit/secrets.toml` is already in `.gitignore` — keep it that way
- Rotate your key immediately at Google Cloud Console if it is ever exposed

---

## 📄 License

MIT — free to use and modify.
