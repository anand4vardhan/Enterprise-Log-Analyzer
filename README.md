# Enterprise Log Analyzer

A Python-based CLI application that parses log files, stores them in an SQLite database, and performs various log analysis operations.

The project is designed to demonstrate:

- Object-Oriented Programming (OOP)
- Regular Expressions
- SQLite Database Operations
- Python Logging
- Command Line Interface (CLI)
- Data Analysis

---

## Features

- Search `.log` files recursively from any folder
- Parse log entries into Python objects
- Store parsed logs in SQLite
- Filter logs by:
  - Log Level
  - Date
  - Date Range
  - Time
  - Keyword
- View latest and oldest log entries
- Display log summary
- Show log level distribution
- Show top occurring log messages
- Show top occurring error messages

---

## Technologies Used

- Python 3.x
- SQLite3
- argparse
- pathlib
- Regular Expressions (re)

---

## Project Structure

```
LoggerAnalyzer/
│
├── main.py
├── requirements.txt
│
├── src/
│   ├── analyzer.py
│   ├── database.py
│   ├── log_entry.py
│   ├── log_finder.py
│   └── parser.py
│
├── data/
│   └── logger.db
│
├── sample_logs/
│
└── reports/
```

---

## Log Format Supported

The parser expects log entries in the following format:

```
YYYY-MM-DD HH:MM:SS [LEVEL] Message
```

Example:

```
2026-07-01 10:25:42 [ERROR] DB2 Connection Timeout (event_id=1001)
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/<your-username>/LoggerAnalyzer.git

cd LoggerAnalyzer
```

Create virtual environment

```bash
python -m venv env
```

Activate

### Windows

```bash
env\Scripts\activate
```

### Linux / macOS

```bash
source env/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Usage

## Step 1 : Load Log Files

Parse all log files and create the SQLite database.

```bash
python main.py load --folder "A:\AIML\LogProject"
```

This will

- Search all `.log` files recursively
- Parse log entries
- Create SQLite database
- Insert all log records

---

## Step 2 : Analyze Logs

### Display Summary

```bash
python main.py analyze summary
```

---

### Filter by Level

```bash
python main.py analyze level ERROR
```

---

### Filter by Date

```bash
python main.py analyze date 2026-07-01
```

---

### Search Keyword

```bash
python main.py analyze search Timeout
```

---

### Show Latest Logs

```bash
python main.py analyze latest
```

---

### Show Oldest Logs

```bash
python main.py analyze oldest
```

---

### Top Messages

```bash
python main.py analyze topmsg
```

---

### Top Error Messages

```bash
python main.py analyze toperror
```

---

# Example Summary

```
======================================================================

                    ENTERPRISE LOG ANALYZER

======================================================================

Total Logs               : 1245

Date Range               : 2026-07-01 to 2026-07-07

Log Levels
----------------------------------------------------------------------
INFO                     520
DEBUG                    310
ERROR                    240
WARNING                  120
CRITICAL                  55

Top Messages
----------------------------------------------------------------------
User Login Successful              145
Payment Processed                  120
Cache Refreshed                     98

Top Error Messages
----------------------------------------------------------------------
DB2 Connection Timeout              34
Unhandled Exception                 29
Invalid Password Attempt            21

Latest Logs
----------------------------------------------------------------------
DATE         | TIME      | LEVEL      | MESSAGE
----------------------------------------------------------------------
2026-07-07   | 15:31:49  | CRITICAL   | Timeout while calling API
2026-07-07   | 18:42:18  | WARNING    | Disk usage exceeded threshold

======================================================================
```

---

# Future Enhancements

- Streamlit Dashboard
- Data Visualization
- CSV Export
- Excel Export
- PDF Reports
- REST API using FastAPI
- Unit Tests
- Docker Support

---

# Learning Outcomes

This project demonstrates practical experience with:

- Python OOP
- File Handling
- Regular Expressions
- SQLite CRUD Operations
- SQL Aggregation
- CLI Development
- Software Design
- Data Processing

---

# Author

**Anand Vardhan**

Mainframe Developer | Python Developer | AI/ML Enthusiast
