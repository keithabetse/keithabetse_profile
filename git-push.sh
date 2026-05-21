#!/usr/bin/env bash

# Run this from Git Bash in the project root.
# Replace the URL below with your GitHub repo URL.

cd /c/Users/keithabetse.moleleki/Desktop/keithabetse_profile/keithabetse_profile

git init

git add .

git commit -m "Ready for Render deployment"

git branch -M main

git remote add origin https://github.com/keithabetse/keithabetse_profile.git

git push -u origin main
