"""
this file helps you to setup github in your vs code all via terminal
"""
'''
tools needed:
1. git Bash
2. github CLI

commands to follow:
1. initialize your local repo using - git init

2. config your git using -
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
# Option A (manual create repo on GitHub), then:
git remote add origin https://github.com/yourusername/repo-name.git
git branch -M main
git push -u origin main
# Option B (if using gh):
gh auth login
gh repo create repo-name --public --source=. --remote=origin --push

'''

