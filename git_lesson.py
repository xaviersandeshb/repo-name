"""
this file helps you to setup github in your vs code all via terminal
"""
'''
tools needed:
1. git Bash
2. github CLI

commands to follow:
1. Navigate to your project folder and initialize git (your local repo) using - git init

2. config your git authour details at each commit using -
git --version                    # should show git version
git config --global user.name "Your Name"
git config --global user.email "your_email@example.com"

or else your commit will fail

3. stage your file - git add <your file name> ===> here if to include all files in folder use . or else give file name

4. git commit -m "comments about your file changes etc.."

5. now github login in terminal using - gh auth login
then choose - 
github.com, 
HTTPS, 
authenticate your creds -Y, 
Login with browser, 
copy code and open link and submit code and click authorize github

6. create repo in github via vscode using 2 options - 
we need to use option  A , when we already created an repo via webiste. so connect to an existing repo or to create repo by default without controls(access, source) use this option A
# Option A (manual create repo on GitHub), then:
git remote add origin https://github.com/yourusername/repo-name.git

use option B, when you need complete control while creating repo via VS code. 
# Option B (if using gh):
gh auth login ===> helps in authenticating with your github account 
gh repo create <desired-repo-name> --public --source=. --remote=origin 


7. change the branch from master to main (optional) - switching branches in repo
when we created repos using above options whereas 
in option A - branch name will be main in the created repo
in option B - branch name will be master in the created repo

so to change your branch name before committing changes to the file use -
git branch -M main

8. Now to push ypur local repo data  into that remote repo branch use -
git push -u origin main

*** Note ***: once repo is created by any of the options in step 6 - the remote is set with some default url based on repo. so we cannot add new remote , if we try to do so we get error, 

PS D:\PYTHON DS> git remote add origin https://github.com/xaviersandeshb/sample.git 
error: remote origin already exists.

to solve this -
1. first check remote version  -  git remote -v
2. remove remote - git remote remove origin

and now newly u can connect/create to repo using option A or create new repo using option B.

Once your remote repo is set up, the daily workflow is:

git init (if new folder)
git add . → stage changes
git commit -m "your message" → commit
git push → upload to GitHub
'''


