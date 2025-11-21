# Personal To-Do List Application

## Overview
A simple command-line Personal To-Do List application in Python. Features:
- Add, view, edit, mark complete, delete tasks
- Categorize tasks (Work, Personal, Urgent, etc.)
- Persist tasks to `tasks.json`

## Requirements
- Python 3.7+
- No external libraries required

## Files
- `todo.py` - main program
- `tasks.json` - automatically created to store tasks
- `README.md` - this file

## How to run
1. Open terminal/command prompt.
2. Navigate to project directory.
3. Run: `python todo.py` (or `python3 todo.py`).
4. Use the menu to add/view/edit/delete tasks.
5. Choose "Save & Exit" to persist tasks.

## Notes & Improvements
- To add a GUI, create a Tkinter front-end that calls the same save/load functions.
- Add due dates, reminders, priority levels, or sync with an online service.
- For multi-user or larger scale, consider using SQLite or a remote DB.

## Author
Luhipriya — Project for learning file handling and basic UI in Python.
