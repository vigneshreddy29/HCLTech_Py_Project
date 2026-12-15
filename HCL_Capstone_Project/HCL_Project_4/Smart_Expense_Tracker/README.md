# Smart Expense Tracker and Monthly Report

A Python command-line project for recording income and expenses and understanding monthly spending. It uses SQLite for storage, Pandas for calculations and Matplotlib for charts.

## Setup (Windows)

Extract the ZIP and open the `Smart_Expense_Tracker` folder in VS Code. Open a terminal in that folder and run:

```powershell
py -m pip install -r requirements.txt
py main.py
```

On Linux/macOS use `python3` instead of `py`.

## Menu

| Option | Action |
|---|---|
| 1 | Add a transaction |
| 2 | View transactions and their IDs |
| 3 | Edit a transaction by ID |
| 4 | Delete a transaction by ID |
| 5 | Import CSV (press Enter for the sample file) |
| 6 | Export transactions to CSV |
| 7 | Monthly report |
| 8 | Category spending chart |
| 9 | Monthly spending trend |
| 0 | Exit |

## Example

The database contains 14 sample transactions from October to December 2026. Select 7 and enter `2026-11` to see income 8000, expenses 4699 and balance 3301. Select 8 with the same month for the category chart, or 9 for the trend chart. Close each chart to return to the menu.

Dates use YYYY-MM-DD and months use YYYY-MM. Amounts must be finite and positive. Choose income or expense and one of the categories printed by the menu. The sample amounts use a single currency (INR assumed). Balance means income minus expenses for the selected month, not cumulative savings. The trend shows months with recorded expenses. CSV imports skip exact matching transactions to avoid repeated sample imports; identical legitimate transactions can be entered manually.

## Files

- `main.py`: Transaction class, SQLite operations, reports, charts and menu.
- `test_main.py`: Unit tests using an in-memory database.
- `requirements.txt`: Python dependencies.
- `data/transactions.csv`: Sample input.
- `data/expenses.db`: SQLite database.
- `outputs/`: Generated reports, charts, test results and CSV export.
- `screenshots/`: Actual Linux terminal and chart screenshots of the demonstration.

## Tests

```powershell
py -m unittest -v
```

Tests cover zero/negative amounts, invalid dates, unknown categories, empty months, editing missing records and monthly calculations. The included test output was generated on Linux. The screenshots were captured during actual Linux execution. Windows execution has not been verified. The demonstration adds, edits and deletes a temporary transaction, leaving the original 14 records. The CSV import screenshot shows duplicate sample rows being skipped.

## Design

The Transaction class validates inputs. SQLite stores records and assigns IDs. Pandas filters transactions by month and groups expenses by category. Matplotlib displays the two required charts. No login, budget alerts or web interface is included.
