# Student Performance Analytics System

A menu-driven Python application for faculty to manage student marks and identify students who need academic support. HCL Placement Training – Project 1.

## Setup (Windows)

Install Python 3, extract the ZIP, and open a terminal in this folder.

```cmd
py -m pip install -r requirements.txt
py main.py
```

On Linux/macOS use `python3` instead of `py`.

## Usage

The database already contains ten sample students. Choose 1 to add a student, 2 to update all details for an existing roll number, 3 to search, 4 to list records, 5 to import CSV (press Enter for the sample file), 6 to generate a report, 7 to display and save the chart, or 8 to exit. Duplicate roll numbers are rejected. Close the chart window to return to the menu.

## Calculations

Five subjects: Maths, Python, DBMS, OS and English. Each mark must be between 0 and 100. Total is the sum; average is total divided by five. A student passes only if every subject is at least 40. Grades are O (90+), A+ (80+), A (70+), B+ (60+), B (50+), C (40+) or F if any subject is failed. Pass percentage is passed students divided by total students times 100. Academic support is suggested for failed students or averages below 50. These thresholds are project assumptions, not HCL-specified rules.

## Files

- `main.py`: Student class, SQLite operations, CSV import, Pandas analysis and menu.
- `test_main.py`: unit tests using an in-memory database.
- `requirements.txt`: Pandas and Matplotlib dependencies; SQLite and unittest are built in.
- `data/`: sample CSV and SQLite database.
- `outputs/`: generated report, subject-average chart and test results.
- `screenshots/`: terminal demonstrations.

## Testing

```cmd
py -m unittest -v
```

The sample has 10 students, 8 passing and 2 failing (80% pass rate). Tests cover duplicate roll numbers, blank names, invalid marks, failed subjects, totals and averages, and empty CSV files. All six tests passed on Windows (0.022 seconds, see screenshots/test_results.png) and were rerun successfully on Linux (see outputs/test_results.txt).

The application uses local files only. No login, web server or external database is needed.

## Demonstration screenshots

The screenshots were captured on Windows after adding S011 (Rahul Kumar). The bundled database and generated outputs retain the original ten-student sample so the add operation can be repeated.

- [Student input](screenshots/student_input.png)
- [Student search](screenshots/student_search.png)
- [Performance report](screenshots/performance_report.png)
- [Subject averages chart](screenshots/performance_chart.png)
- [Unit test results](screenshots/test_results.png)

The demonstration shows 11 students, 9 passing, and an 81.82% pass rate. The captured report lists only the two failed students under academic support; the bundled code also lists passing students whose average is below 50 (IT102 in the sample). This difference is retained transparently.
