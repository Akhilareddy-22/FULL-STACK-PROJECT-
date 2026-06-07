# DEVANA Construction Estimator

## Overview

DEVANA Construction Estimator is a Full Stack Web Application developed using FastAPI and MySQL. It helps users estimate construction costs and material requirements based on the built-up area of a building.

## Features

* Construction cost estimation
* Cement requirement calculation
* Steel requirement calculation
* Brick requirement calculation
* User-friendly web interface
* Data storage using MySQL database

## Technologies Used

### Frontend

* HTML
* CSS
* JavaScript

### Backend

* Python
* FastAPI

### Database

* MySQL

## Project Structure

DEVANA-CONSTRUCTION-ESTIMATOR/
DEVANA-CONSTRUCTION-ESTIMATOR/
│
├── main.py                 # FastAPI application
├── database.py             # MySQL connection
├── models.py               # Database tables
├── schemas.py              # Request/Response models
├── crud.py                 # Database operations
├── requirements.txt        # Required packages
│
├── templates/
│   ├── index.html
│   ├── estimate.html
│   └── report.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── images/
│
├── reports/
│   └── generated_reports
│
└── database/
    └── devana_estimator.sql

## Installation

1. Clone the repository

```bash
git clone <repository-url>
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the application

```bash
uvicorn main:app --reload
```

4. Open the browser

```text
http://127.0.0.1:8000
```

## Cost Estimation Formula

* Cost = Area × ₹2200
* Cement = Area × 0.4 Bags
* Steel = Area × 4 Kg
* Bricks = Area × 8 Nos

## Future Enhancements

* PDF report generation
* Material price updates
* User authentication
* Online deployment
* Project history tracking


