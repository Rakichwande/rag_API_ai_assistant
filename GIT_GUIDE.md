# Git & GitHub Workflow Guide

Complete step-by-step guide to version control your AI assistant project.

## Part 1: Initial Setup (Do Once)

### Step 1: Install Git (if not already installed)

Check if Git is installed:
```bash
git --version
```

If not installed:
```bash
sudo apt update
sudo apt install git
```

### Step 2: Configure Git (First Time Only)

Tell Git who you are:
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

Verify:
```bash
git config --global --list
```

### Step 3: Create GitHub Account

If you don't have one: https://github.com/signup

### Step 4: Set Up SSH Key (Recommended)

This lets you push/pull without entering password every time.

**Generate SSH key:**
```bash
ssh-keygen -t ed25519 -C "your.email@example.com"
```

Press Enter for default location, optionally add a passphrase.

**Copy your public key:**
```bash
cat ~/.ssh/id_ed25519.pub
```

**Add to GitHub:**
1. Go to GitHub → Settings → SSH and GPG keys
2. Click "New SSH key"
3. Paste your public key
4. Save

**Test connection:**
```bash
ssh -T git@github.com
```

Should say: "Hi username! You've successfully authenticated..."

---

## Part 2: Initialize Your Project

### Step 1: Navigate to Your Project

```bash
cd ~/projects/ai_assistant  # or wherever your project is
```

### Step 2: Initialize Git Repository

```bash
git init
```

You should see: "Initialized empty Git repository in ..."

### Step 3: Add Files to Staging

```bash
# Add all files (respects .gitignore)
git add .

# Or add specific files
git add simple_rag.py
git add README.md
git add requirements.txt
```

**Check what will be committed:**
```bash
git status
```

Should show files in green (staged) and red (unstaged).

### Step 4: Make Your First Commit

```bash
git commit -m "Initial commit: Basic RAG system implementation"
```

**Good commit message format:**
- Short summary (50 chars or less)
- Use present tense: "Add feature" not "Added feature"
- Be descriptive but concise

---

## Part 3: Create GitHub Repository

### Step 1: Create Repo on GitHub

1. Go to https://github.com
2. Click the "+" icon → "New repository"
3. Name it: `ai-assistant` (or your choice)
4. **Don't** check "Initialize with README" (you already have one)
5. Click "Create repository"

### Step 2: Link Local Repo to GitHub

GitHub will show you commands. Copy the "push an existing repository" section:

```bash
git remote add origin git@github.com:YOUR_USERNAME/ai-assistant.git
git branch -M main
git push -u origin main
```

**Explanation:**
- `git remote add origin` - Links your local repo to GitHub
- `git branch -M main` - Renames default branch to "main"
- `git push -u origin main` - Uploads your code to GitHub

### Step 3: Verify

Go to your GitHub repo URL. You should see all your files!

---

## Part 4: Daily Workflow (This is what you'll do regularly)

### When You Make Changes

```bash
# 1. Check what you changed
git status

# 2. See the actual changes
git diff

# 3. Add changed files
git add simple_rag.py          # Specific file
# or
git add .                       # All changed files

# 4. Commit with a message
git commit -m "Add better chunking algorithm"

# 5. Push to GitHub
git push
```

### Example Session

```bash
# You improved the search function
git status                                    # See what changed
git add simple_rag.py                        # Stage the file
git commit -m "Improve search scoring logic" # Commit locally
git push                                      # Upload to GitHub
```

---

## Part 5: Useful Git Commands

### Checking Status

```bash
git status              # See what's changed
git log                 # See commit history
git log --oneline       # Compact history
```

### Undoing Changes

```bash
# Undo changes to a file (before staging)
git checkout -- simple_rag.py

# Unstage a file (after git add, before commit)
git reset HEAD simple_rag.py

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Undo last commit (discard changes) - DANGEROUS
git reset --hard HEAD~1
```

### Working with Remote

```bash
# See your remote repository
git remote -v

# Pull latest changes from GitHub
git pull

# Check if you're up to date
git status
```

---

## Part 6: Branching (For Experiments)

### Why Branch?

Keep your `main` branch stable. Experiment in branches.

### Basic Branch Workflow

```bash
# Create a new branch
git checkout -b feature-embeddings

# Make changes, commit them
git add .
git commit -m "Add vector embedding support"

# Push the branch to GitHub
git push -u origin feature-embeddings

# Switch back to main
git checkout main

# Merge your feature into main
git merge feature-embeddings

# Delete the branch (optional)
git branch -d feature-embeddings
```

---

## Part 7: Best Practices

### Commit Often

Small, frequent commits are better than huge ones:
```bash
# ✅ Good
git commit -m "Add chunk size parameter"
git commit -m "Fix search scoring bug"
git commit -m "Update README with examples"

# ❌ Bad
git commit -m "Changed a bunch of stuff"
```

### Write Good Commit Messages

```bash
# Good messages
git commit -m "Add support for PDF files"
git commit -m "Fix memory leak in search function"
git commit -m "Update documentation for v2.0"

# Bad messages
git commit -m "fix"
git commit -m "asdf"
git commit -m "changes"
```

### Don't Commit Generated Files

Your `.gitignore` already excludes:
- `venv/` - Virtual environment
- `data/` - Generated text files
- `__pycache__/` - Python bytecode

### Pull Before You Push

If working from multiple computers:
```bash
git pull    # Get latest changes
# make your changes
git push    # Upload your changes
```

---

## Part 8: Cheat Sheet

### Daily Commands (90% of what you'll use)

```bash
# See what changed
git status

# Stage changes
git add filename.py
# or
git add .

# Commit
git commit -m "Descriptive message"

# Push to GitHub
git push

# Pull from GitHub
git pull

# See history
git log --oneline
```

---

## Part 9: Common Scenarios

### Scenario 1: "I made changes but haven't committed"

```bash
git status              # See what changed
git add .               # Stage everything
git commit -m "Message" # Commit
git push                # Push to GitHub
```

### Scenario 2: "I want to undo my last commit"

```bash
git reset --soft HEAD~1  # Undo commit, keep changes
# Make fixes
git add .
git commit -m "Fixed version"
git push
```

### Scenario 3: "I want to see what I changed"

```bash
git diff                        # Changes not staged
git diff --staged               # Changes staged
git diff HEAD~1                 # Compare to last commit
```

### Scenario 4: "I accidentally committed sensitive data"

```bash
# Remove from Git but keep file locally
git rm --cached secrets.txt
echo "secrets.txt" >> .gitignore
git add .gitignore
git commit -m "Remove sensitive data"
git push
```

### Scenario 5: "Working on multiple computers"

**On Computer A:**
```bash
git add .
git commit -m "Added feature X"
git push
```

**On Computer B:**
```bash
git pull                 # Get changes from A
# continue working
```

---

## Part 10: GitHub-Specific Features

### Viewing Your Code Online

Your repo: `https://github.com/YOUR_USERNAME/ai-assistant`

### README.md

GitHub automatically displays `README.md` on your repo page. Make it good!

### Releases

Tag important versions:
```bash
git tag -a v1.0 -m "First release"
git push origin v1.0
```

### .github/ Directory (Advanced)

Later you can add:
- GitHub Actions (automated testing)
- Issue templates
- Pull request templates

---

## Quick Reference Card

```bash
# Setup (once)
git init
git remote add origin git@github.com:user/repo.git

# Daily workflow
git status              # What changed?
git add .               # Stage changes
git commit -m "msg"     # Commit locally
git push                # Upload to GitHub

# Getting updates
git pull                # Download from GitHub

# Branching
git checkout -b branch-name    # Create branch
git checkout main              # Switch to main
git merge branch-name          # Merge branch

# Undo
git reset --soft HEAD~1        # Undo last commit
```

---

## Your First Commits Plan

Here's what your commit history might look like:

1. `Initial commit: Basic RAG system`
2. `Add requirements.txt and .gitignore`
3. `Update README with installation instructions`
4. `Add example usage scripts`
5. `Improve search scoring algorithm`
6. `Add support for multiple file formats`
7. `Fix bug in chunking logic`
8. etc.

Each commit should be a logical unit of work.

---

## Need Help?

```bash
git help                # General help
git help commit         # Help for specific command
```

Or search: "git how to [what you want to do]"

---

**Ready to start?** Go to Part 2 and initialize your repository!