<img width="1918" height="765" alt="image" src="https://github.com/user-attachments/assets/785749c7-aa04-4e7b-b84f-eae354e8aea1" />
<img width="1918" height="1015" alt="image" src="https://github.com/user-attachments/assets/2ccfb00f-0ba1-4e41-a3e1-a39378cac315" />
<img width="1918" height="997" alt="image" src="https://github.com/user-attachments/assets/79f7f63e-54c7-4f68-8df1-9cd8cab3cea4" />
<img width="1918" height="1012" alt="image" src="https://github.com/user-attachments/assets/969386e9-00d2-429f-8477-f5b8dfd79d68" />
<img width="1918" height="1007" alt="image" src="https://github.com/user-attachments/assets/04965a54-4f77-44fa-9181-0e0d157ccf41" />


# AI-Powered Name Intelligence System

## Overview

AI-Powered Name Intelligence System is a full-stack web application developed using Python, Flask, Machine Learning, Scikit-Learn, REST APIs, SQLite, Bootstrap, and Chart.js. The project combines user management with AI-powered predictions to provide intelligent insights from names.

The system enables users to perform CRUD operations, predict gender using a trained machine learning model, predict nationality through API integration, visualize analytics through interactive dashboards, and export user data efficiently.

---

## Features

* User Management (Create, Read, Update, Delete)
* Gender Prediction using Machine Learning
* Nationality Prediction via API Integration
* REST API Endpoints
* Dashboard Analytics and Data Visualization
* Interactive Charts using Chart.js
* Search and Pagination
* Rename History Tracking
* SQLite Database Integration
* Responsive Bootstrap User Interface
* Export Data to Excel and PDF
* Dark Mode Support

---

## Technologies Used

### Backend

* Python
* Flask
* SQLite
* REST APIs

### Machine Learning

* Scikit-Learn
* Pandas
* NumPy

### Frontend

* HTML5
* CSS3
* Bootstrap 5
* JavaScript
* Chart.js

---

## Project Structure

```text
AI-Name-Intelligence-System/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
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

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/AI-Name-Intelligence-System.git
cd AI-Name-Intelligence-System
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

Application runs at:

```text
http://127.0.0.1:5000
```

---

## API Endpoints

### Get All Users

```http
GET /api/users
```

### Get User By ID

```http
GET /api/users/<id>
```

### Create User

```http
POST /api/users
```

Example Request:

```json
{
  "name": "Alice"
}
```

### Update User

```http
PUT /api/users/<id>
```

### Delete User

```http
DELETE /api/users/<id>
```

---

## Machine Learning Model

The application uses a trained Scikit-Learn model to predict gender based on user names. The model can be retrained using:

```bash
python ml/train_gender.py
```

---

## Dashboard Analytics

The dashboard provides:

* Gender Distribution Analysis
* Nationality Statistics
* User Growth Trends
* Interactive Visual Charts

---

## Database

SQLite is used as the primary database for storing:

* User Records
* Prediction Results
* Rename History
* Analytics Data

---

## Future Enhancements

* JWT Authentication
* User Login System
* Cloud Database Support
* Docker Deployment
* Advanced AI Models
* Multi-language Support

---

## Author

Komera Anantu Babu

* GitHub: https://github.com/kanantubabu-jpg
* LinkedIn: https://www.linkedin.com/in/komeraanantu-babu

---

## License

This project is created for educational, learning, and portfolio purposes.
