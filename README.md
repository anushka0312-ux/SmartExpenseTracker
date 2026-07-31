# Smart Expense Tracker API

## Overview

A REST API built using FastAPI to manage personal expenses.

## Features

- Create Expense
- Get All Expenses
- Get Expense by ID
- Update Expense
- Delete Expense
- Filter Expenses
- Expense Summary

## Installation

```bash
pip install -r requirements.txt
```

## Run the Server

```bash
uvicorn src.main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

## Run Tests

```bash
python -m pytest
```
