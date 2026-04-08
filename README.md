# Team Daily Activity Tracker

A Streamlit web application for logging, searching, and managing daily team activities. Built with Python and SQLite.

## Features

- **Log Activities** — Record daily tasks with employee name, category, task type, duration, and notes
- **Search** — Look up activities by keyword across all fields
- **Overview** — View all logged activities in one place
- **Edit & Delete** — Amend or remove entries with confirmation safeguards
- **Audit History** — Full history log of all amendments and deletions

## Tech Stack

- **Frontend:** Streamlit
- **Backend:** Python, SQLite
- **Database:** SQLite with automatic schema initialisation

## Getting Started

### Prerequisites

- Python 3.8+

### Installation

```bash
git clone https://github.com/marcongg/Team-Daily-Activity-Tracker.git
cd Team-Daily-Activity-Tracker
pip install -r requirements.txt
```

### Run

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

## Project Structure

```
team-daily-activity-tracker/
├── app.py          # Streamlit UI and page logic
├── db.py           # Database operations (CRUD + history)
└── README.md
```
