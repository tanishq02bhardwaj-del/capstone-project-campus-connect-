# CampusConnect — Campus Event & Participation Management System

A beginner-friendly ADA capstone project built with Python and Streamlit. It is designed for a quick practical demonstration and uses local JSON files (no database account, API keys, or `.env` file).

## Features
- Dashboard metrics and charts
- Explore and search events (linear search)
- Category filtering and sorting
- Student registration with duplicate and capacity checks
- Add, edit, and delete events
- Participant list and CSV export
- JSON local persistence

## Requirements
- Python 3.10 or newer
- Internet connection for the first install of packages

## Run in Windows / VS Code
1. Extract the ZIP.
2. Open the `CampusConnect` folder in VS Code.
3. Open Terminal → New Terminal.
4. Run:
   ```powershell
   python -m pip install -r requirements.txt
   python -m streamlit run app.py
   ```
5. Streamlit will open the app in your browser. If it doesn't, use the localhost link printed in the terminal.

Alternatively, double-click `run_windows.bat` (Windows).

## Data
Initial sample events are created automatically in `data/events.json`. Student registrations are stored in `data/registrations.json`. These are local demo files; do not use real sensitive student information.

## ADA concepts
- Linear search: search event fields for a matching query, O(n).
- Filtering: inspect each event and keep matching records, O(n).
- Sorting: arrange results by key, O(n log n) average.
- Lists and dictionaries: store event and registration records.

## Project scope
This is an academic demonstration prototype. It does not implement real authentication or secure production data handling.
