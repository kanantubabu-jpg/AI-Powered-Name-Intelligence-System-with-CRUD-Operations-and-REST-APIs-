# AI-Powered Name Intelligence System with CRUD Operations and REST APIs

Project structure:


Run `python app.py` to start the Flask application.
# AI-Powered Name Intelligence System

## Project Overview

This application is a complete professional full-stack web system built with Python, Flask, SQLite, REST APIs, machine learning, Bootstrap 5, and Chart.js.
It manages user records, predicts gender from names with a trained ML model, integrates nationality predictions via Nationalize.io, tracks rename history, and provides export and dashboard analytics.

## Folder Structure

```
AI-Name-Intelligence-System/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── models/
├── api/
├── services/
├── ml/
├── templates/
├── static/
├── exports/
├── database/
└── users.db
```

## Features

- User management: add, view, edit, delete, search, and pagination.
- Machine learning gender prediction with a trained Scikit-Learn model.
- Nationality prediction via Nationalize.io.
- Rename history tracking with timestamps.
- Dashboard analytics with charts: gender, nationality, and user growth.
- REST API endpoints for user CRUD operations.
- Export users to Excel and PDF.
- Dark mode toggle and responsive Bootstrap interface.

## Installation

1. Create a Python environment:
	```bash
	python -m venv venv
	.\venv\Scripts\activate
	```
2. Install dependencies:
	```bash
	pip install -r requirements.txt
	```
3. Run the app:
	```bash
	python app.py
	```

## API Documentation

Base URL: `http://127.0.0.1:5000`

- `GET /api/users` - List all users.
- `GET /api/users/<id>` - Get a single user.
- `POST /api/users` - Create a user. JSON body: `{ "name": "Alice" }`
- `PUT /api/users/<id>` - Update a user. JSON body: `{ "name": "Alicia" }`
- `DELETE /api/users/<id>` - Delete a user.

## Running the ML Training Script

Train the gender prediction model:
```bash
python ml/train_gender.py
```

## Notes

- The app uses `database/users.db` for SQLite storage.
- The admin login uses environment variables `ADMIN_USERNAME` and `ADMIN_PASSWORD` or defaults to `admin` / `Admin@123`.
- Exports are saved to the `exports/` folder.

## License

This project is provided as a demonstration full-stack application.
