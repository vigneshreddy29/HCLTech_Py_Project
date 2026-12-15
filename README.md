# HCL Python Capstone Projects

This repository contains two capstone projects developed as part of the HCL Placement Training Programme. These projects focus on applying Python programming, object-oriented programming, database management, data analysis and visualization to real-world problems.

## Projects Overview

| Project | Title | Description |
|---|---|---|
| Project 1 | Student Performance Analytics System | Manages student records, calculates academic performance and identifies students who need academic support. |
| Project 4 | Smart Expense Tracker and Monthly Report | Manages personal income and expenses and generates monthly financial reports and spending visualizations. |

## Project 1: Student Performance Analytics System

A menu-driven Python application that helps faculty members manage student records and analyze academic performance.

### Features

- Add, update, search and display student records.
- Validate student details and subject marks.
- Store student records using SQLite.
- Import student records from CSV files.
- Calculate total marks, average, grade and pass percentage.
- Generate subject-wise performance reports.
- Identify students who need academic support.
- Visualize subject averages using Matplotlib.

## Project 4: Smart Expense Tracker and Monthly Report

A menu-driven Python application that helps users track their income and expenses and understand their monthly spending patterns.

### Features

- Add, view, edit and delete transactions.
- Validate transaction dates, categories, types and amounts.
- Store transactions using SQLite.
- Import and export transactions through CSV files.
- Calculate monthly income, expenses and balance.
- Generate category-wise spending reports.
- Visualize category-wise expenses and monthly spending trends.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| OOP | Student and transaction management |
| Pandas | Data processing and analysis |
| SQLite | Persistent data storage |
| CSV | Data import and export |
| Matplotlib | Data visualization |
| Datetime | Date validation and processing |
| Unittest | Application testing |

## Repository Structure

```text
HCL-Python-Capstone-Projects/
├── Student_Performance_Analytics/
│   ├── main.py
│   ├── test_main.py
│   ├── requirements.txt
│   ├── README.md
│   ├── data/
│   ├── outputs/
│   └── screenshots/
│
├── Smart_Expense_Tracker/
│   ├── main.py
│   ├── test_main.py
│   ├── requirements.txt
│   ├── README.md
│   ├── data/
│   ├── outputs/
│   └── screenshots/
│
└── README.md
```

## Installation and Usage

### Prerequisites

- Python 3
- Pandas
- Matplotlib

### Run Project 1

```bash
cd Student_Performance_Analytics
python -m pip install -r requirements.txt
python main.py
```

### Run Project 4

```bash
cd Smart_Expense_Tracker
python -m pip install -r requirements.txt
python main.py
```

## Testing

Navigate to the respective project folder and run:

```bash
python -m unittest -v
```

| Project | Tests Passed | Tests Failed |
|---|---:|---:|
| Student Performance Analytics System | 6 | 0 |
| Smart Expense Tracker | 6 | 0 |
| **Total** | **12** | **0** |

The test cases cover input validation, invalid records, empty datasets, duplicate student records and calculation accuracy.

## Reports and Screenshots

Each project contains:

- Sample datasets and SQLite database.
- Generated analytical reports.
- Matplotlib charts.
- Application execution screenshots.
- Unit test results.
- Individual README with detailed instructions.

## Learning Outcomes

- Applying Python fundamentals and OOP concepts.
- Performing database operations using SQLite.
- Processing and analyzing data using Pandas.
- Handling invalid inputs and exceptions.
- Creating meaningful data visualizations.
- Writing and executing unit tests.
- Organizing and documenting Python projects.

## Conclusion

These projects demonstrate the practical application of Python and data analytics concepts through simple, functional applications that address everyday academic and financial problems.

Developed as part of the HCL Placement Training Programme.
