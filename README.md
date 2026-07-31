# Smart Expense Tracker API

## Overview

A REST API built using **FastAPI** to manage personal expenses.

## Features

- Add Expense
- View All Expenses
- View Expense by ID
- Update Expense
- Delete Expense
- Filter Expenses by Category
- Expense Summary (Overall and Category-wise)
- Interactive Swagger Documentation

## Installation

```bash
pip install -r requirements.txt
```

## Run the Server

```bash
uvicorn src.main:app --reload
```

The API will be available at:

- http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs

## Run Tests

```bash
python -m pytest
```

## Project Structure

```text
SmartExpenseTracker/
├── src/
├── tests/
├── README.md
├── AI_NOTES.md
├── requirements.txt
└── pytest.ini
```
