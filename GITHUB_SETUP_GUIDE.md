# 🐙 GitHub Setup Guide - Push Your Code

## Overview

You need to push your code to GitHub so Render can access it. This guide walks you through it step-by-step.

---

## Prerequisites

- Git installed on your computer
- GitHub account (free at https://github.com)

---

## Step 1: Check if Git is Installed

Open Command Prompt/Terminal and run:

```bash
git --version
```

You should see something like: `git version 2.39.0`

**If not installed:** Download from https://git-scm.com

---

## Step 2: Configure Git (First Time Only)

```bash
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

Replace:
- `Your Name` with your actual name
- `your@email.com` with your GitHub email

---

## Step 3: Create GitHub Repository

1. Go to https://github.com
2. Sign in (or create account if needed)
3. Click **+** → **New repository**
4. Fill in:
   - **Repository name:** `cricket-prediction` (or any name)
   - **Description:** `Flask Cricket Prediction App`
   - **Visibility:** Public (so Render can access)
   - **Initialize this repository with:** Leave unchecked
5. Click **Create repository**

**Result:** You get a URL like `https://github.com/YOUR_USERNAME/cricket-prediction.git`

---

## Step 4: Push Your Code to GitHub

### In Command Prompt/Terminal:

```bash
# 1. Navigate to your project
cd "c:\Users\USER\OneDrive\Desktop\game"

# 2. Initialize git repository
git init

# 3. Add all files
git add .

# 4. Create initial commit
git commit -m "Initial commit: Flask cricket prediction app ready for Render"

# 5. Add remote (replace with your GitHub URL)
git remote add origin https://github.com/YOUR_USERNAME/cricket-prediction.git

# 6. Create main branch and push
git branch -M main
git push -u origin main
```

**Replace:** `YOUR_USERNAME` with your GitHub username

**Expected output:**
```
Enumerating objects: XX, done.
Counting objects: 100% (XX/XX), done.
...
To https://github.com/YOUR_USERNAME/cricket-prediction.git
 * [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.
```

---

## Step 5: Verify on GitHub

1. Go to your repository: `https://github.com/YOUR_USERNAME/cricket-prediction`
2. You should see all your files listed
3. Check files are there:
   - app.py
   - requirements.txt
   - Procfile ← (new)
   - render.yaml ← (new)
   - templates/
   - static/
   - .env.example (NOT .env - it should be gitignored)

---

## 📋 Files That Should Be Pushed

✅ **SHOULD be on GitHub:**
- app.py
- requirements.txt
- Procfile (new)
- render.yaml (new)
- All .md documentation files
- templates/ folder
- static/ folder
- .gitignore
- .env.example

❌ **Should NOT be on GitHub:**
- .env (contains your password!)
- __pycache__/
- *.pyc
- venv/

---

## 🔄 Future Updates (After Deployment)

To update your app after it's deployed on Render:

```bash
# Make changes to your code
# Then:

git add .
git commit -m "Update: describe your changes"
git push origin main
```

Render automatically detects the push and redeploys your app! ✓

---

## 🆘 Troubleshooting

### Error: "fatal: not a git repository"

**Fix:**
```bash
cd c:\Users\USER\OneDrive\Desktop\game
git init
```

### Error: "fatal: could not read Username"

**Fix:** When prompted for password, use your **GitHub Personal Access Token** instead of password:

1. Go to GitHub → Settings → Developer settings → Personal access tokens
2. Click **Generate new token**
3. Check: `repo` and `gist`
4. Click **Generate token**
5. Copy the token
6. Paste it when prompted (it won't show as you type)

### Error: "remote origin already exists"

**Fix:**
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/cricket-prediction.git
```

### Error: "Your branch is ahead of 'origin/main'"

**Fix:**
```bash
git push origin main
```

---

## ✅ Success Checklist

- [ ] Git installed on your computer
- [ ] Git configured with your name and email
- [ ] GitHub repository created
- [ ] All code pushed to GitHub
- [ ] .env file is NOT in repository (it's in .gitignore)
- [ ] Procfile is in repository
- [ ] render.yaml is in repository
- [ ] requirements.txt has gunicorn

---

## 🎯 Next: Deploy to Render

Once your code is on GitHub:

1. Go to https://render.com
2. Connect your GitHub account
3. Select your cricket-prediction repository
4. Create Web Service
5. Add environment variables
6. Deploy!

See: **RENDER_DEPLOYMENT_GUIDE.md** for detailed steps

---

## 💡 Commands Reference

```bash
# Check git status
git status

# View commit history
git log --oneline

# See what's tracked
git ls-files

# Undo last commit (keep changes)
git reset --soft HEAD~1

# See what will be pushed
git diff origin/main..HEAD
```

---

## 🔐 Security Note

**NEVER push .env file to GitHub!**

Your `.env` file contains:
- Supabase password
- Database connection string

It's already in `.gitignore`, so it won't be pushed. But double-check:

```bash
git status
```

You should NOT see `.env` in the list.

---

**Your code is now ready to be pushed!** 🚀

Follow the steps above and you'll have your code on GitHub in minutes.

Then it's just 2 clicks on Render to go live! ✨
