# Step-by-Step Guide: Push to GitHub

**Repository**: https://github.com/yashkapur0403/PBL_Project  
**Date**: February 15, 2026

---

## Option 1: Install Git and Push via Command Line (Recommended)

### Step 1: Install Git
1. Download Git from: https://git-scm.com/download/win
2. Run the installer with default settings
3. Restart your terminal/PowerShell

### Step 2: Configure Git (First Time Only)
```bash
git config --global user.name "Yash Kapur"
git config --global user.email "yashkapur0403@gmail.com"
```

### Step 3: Initialize Repository (if not already done)
```bash
cd "C:\Users\HP\OneDrive\Desktop\PBL ML\Model Training"

# If this is a new repository
git init
git remote add origin https://github.com/yashkapur0403/PBL_Project.git

# If repository already exists, verify remote
git remote -v
```

### Step 4: Stage All Changes
```bash
git add .
```

### Step 5: Commit Changes
```bash
git commit -m "feat: Add modular ML pipeline and spatial validation framework

Major Updates:
- Added core_pipeline.py: Reusable ML pipeline class
- Added spatial_validation.py: Spatial CV framework
- Updated README.md: Project status and credits
- Added comprehensive documentation

Technical Improvements:
- Modular, type-hinted implementations
- Scikit-learn compatible structure
- Professional code organization

Project: PBL Climate Calories
Contributor: Yash Kapur
Version: 0.2.0"
```

### Step 6: Push to GitHub
```bash
# First time push
git push -u origin main

# Or if branch is named 'master'
git push -u origin master

# Subsequent pushes
git push
```

---

## Option 2: Use GitHub Desktop (Easiest for Beginners)

### Step 1: Install GitHub Desktop
1. Download from: https://desktop.github.com/
2. Install and sign in with your GitHub account

### Step 2: Add Repository
1. Click "File" → "Add Local Repository"
2. Browse to: `C:\Users\HP\OneDrive\Desktop\PBL ML\Model Training`
3. Click "Add Repository"

### Step 3: Review Changes
- GitHub Desktop will show all modified/new files
- Review the changes in the left panel

### Step 4: Commit
1. In the bottom-left, enter commit message:
   ```
   feat: Add modular ML pipeline and spatial validation framework
   ```
2. In description box, add:
   ```
   Major Updates:
   - Added core_pipeline.py and spatial_validation.py
   - Updated README with project credits
   - Added comprehensive documentation
   
   Project: PBL Climate Calories
   Contributor: Yash Kapur
   Version: 0.2.0
   ```
3. Click "Commit to main"

### Step 5: Push
1. Click "Push origin" button at the top
2. Wait for upload to complete

---

## Option 3: Upload via GitHub Web Interface (Quick but Manual)

### Step 1: Go to Your Repository
Navigate to: https://github.com/yashkapur0403/PBL_Project

### Step 2: Upload New Files
1. Click "Add file" → "Upload files"
2. Drag and drop these NEW files:
   - `core_pipeline.py`
   - `spatial_validation.py`
   - `PROGRESS_UPDATE.md`
   - `CHANGELOG.md`
   - `COMMIT_MESSAGE.txt`
   - `GITHUB_PUSH_GUIDE.md`
   - `PUSH_TO_GITHUB_INSTRUCTIONS.md`

### Step 3: Update Existing Files
For each modified file, click on it and then "Edit":
1. `README.md`
2. `models/baseline/train_models.py`
3. `evaluation/spatial_cv_evaluation.py`
4. `models/optimized/production_model.py`

Copy the updated content from your local files.

### Step 4: Commit Changes
Use this commit message:
```
feat: Add modular ML pipeline and spatial validation framework

Major updates including new modules, updated documentation, and project credits.
Version 0.2.0
```

---

## Files to Push

### New Files (7)
- ✅ `core_pipeline.py`
- ✅ `spatial_validation.py`
- ✅ `PROGRESS_UPDATE.md`
- ✅ `CHANGELOG.md`
- ✅ `COMMIT_MESSAGE.txt`
- ✅ `GITHUB_PUSH_GUIDE.md`
- ✅ `PUSH_TO_GITHUB_INSTRUCTIONS.md`

### Modified Files (4)
- ✅ `README.md`
- ✅ `models/baseline/train_models.py`
- ✅ `evaluation/spatial_cv_evaluation.py`
- ✅ `models/optimized/production_model.py`

---

## Verification After Push

1. Visit: https://github.com/yashkapur0403/PBL_Project
2. Check that README displays correctly
3. Verify new files are visible
4. Confirm credits show "Contributor: Yash Kapur"
5. Check that PROGRESS_UPDATE.md is accessible

---

## Troubleshooting

### "Repository not found"
- Verify the URL: https://github.com/yashkapur0403/PBL_Project
- Check you're logged in to the correct GitHub account
- Ensure repository is public or you have access

### "Permission denied"
- You may need to authenticate with GitHub
- Use Personal Access Token instead of password
- Generate token at: https://github.com/settings/tokens

### "Merge conflicts"
- If repository has changes you don't have locally:
  ```bash
  git pull origin main --rebase
  git push origin main
  ```

### "Large files"
- If any files are >100MB, you'll need Git LFS
- Or exclude them with .gitignore

---

## Quick Command Reference

```bash
# Check status
git status

# See what changed
git diff

# View commit history
git log --oneline

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Discard local changes
git checkout -- <file>

# Pull latest from GitHub
git pull origin main

# Push to GitHub
git push origin main
```

---

## Recommended: Option 1 (Git Command Line)

For ongoing development, I recommend installing Git and using the command line. It's the most powerful and flexible option.

**Quick Install & Push:**
1. Install Git: https://git-scm.com/download/win
2. Open PowerShell in your project folder
3. Run:
   ```bash
   git init
   git remote add origin https://github.com/yashkapur0403/PBL_Project.git
   git add .
   git commit -F COMMIT_MESSAGE.txt
   git push -u origin main
   ```

---

## Need Help?

If you encounter issues:
1. Check the error message carefully
2. Search the error on Stack Overflow
3. Verify your GitHub credentials
4. Ensure repository URL is correct

---

**Project**: PBL Climate Calories  
**Contributor**: Yash Kapur  
**Repository**: https://github.com/yashkapur0403/PBL_Project
