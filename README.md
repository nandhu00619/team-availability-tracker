# Team Availability Tracker 🧑‍💻

A dashboard that displays team members with availability toggles. Changing a toggle updates a boolean value in the database and reflects visually on the frontend.

## Tech Stack
- **Frontend**: HTML, CSS, JavaScript
- **Backend**: Python Flask
- **Database**: SQLite

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
python app.py
```

### 3. Open in browser
Go to: http://localhost:5000

## Features
- ✅ Displays 6 team members with name, role, status
- ✅ Toggle switch to change availability (Available/Busy)
- ✅ Boolean value updated in SQLite database on every toggle
- ✅ Live stats (Available count / Busy count)
- ✅ Filter tabs: All / Available / Busy
- ✅ Conditional rendering based on status

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/team | Get all team members |
| POST | /api/toggle/<id> | Toggle availability for a member |

## Project Structure
```
availtracker/
├── app.py              # Flask backend
├── index.html          # Frontend dashboard
├── requirements.txt
├── README.md
└── availability.db     # Auto-created SQLite database
```
