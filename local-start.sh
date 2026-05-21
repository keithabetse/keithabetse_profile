#!/usr/bin/env bash

# Run this from Git Bash in the project root.
# This installs dependencies and starts the Django development server using SQLite.

cd /c/Users/keithabetse.moleleki/Desktop/keithabetse_profile/keithabetse_profile

../venv/Scripts/python.exe -m pip install -r requirements.txt
export DJANGO_USE_SQLITE=True
../venv/Scripts/python.exe manage.py migrate
../venv/Scripts/python.exe manage.py runserver
