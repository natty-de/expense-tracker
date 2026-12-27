# Expense Tracker

A simple command-line Python application for tracking everyday expenses by category — especially useful if you spend a lot and want a quick look at where your money goes. All data is saved locally in a JSON file using Python's standard library (no extra packages required).

## Features

- **Categorized tracking** — groups expenses by category (e.g., `food`, `transport`, `dress`).
- **Smart duplicate handling** — adding the same expense name in the same category automatically adds to its existing amount.
- **Organized history** — displays all expenses grouped by category, numbered, and formatted to 2 decimal places.
- **Summary stats** — view the total number of expenses, total money spent, and your single biggest expense.
- **Input validation** — rejects empty categories/names, non-numeric values, and amounts `<= 0` without crashing.
- **Persistent storage** — automatically loads and saves expenses in `data.json`, recreating it cleanly if missing or corrupted.

## Getting Started

### Prerequisites

- Python 3.x (uses only the built-in `json` module)

### Run Locally

1. Clone this repository:
   ```bash
   git clone https://github.com/natty-de/expense-tracker.git
   ```
2. Move into the project folder:
   ```bash
   cd expense-tracker
   ```
3. Run the app:
   ```bash
   python main.py
   ```

## Usage

Commands are case-insensitive and ignore extra spaces:

| Command | Action |
|---|---|
| `add` | Record a new expense (prompts for category, name, and amount) |
| `display` | Show all recorded expenses grouped by category |
| `total` | Show the total number of expense entries and total amount spent |
| `big` | Show the single biggest expense by name and amount |
| `exit` | Close the program |

### Example Output

```text
Here are all the expenses

food:
   1. coffee: $20.00
   2. lunch: $150.00
transport:
   1. bus: $15.50
```

## Data Storage

On startup, the program looks for `data.json` in the project directory:

- If `data.json` does not exist (or contains invalid/empty JSON), a fresh `{}` file is created automatically.
- Expenses are stored as nested JSON (`{ "category": { "name": amount } }`).
- `data.json` is listed in `.gitignore` so personal expense data is never pushed to GitHub.

## Project Structure

```text
expense-tracker/
├── main.py      # Expense class, JSON persistence, and CLI menu loop
├── .gitignore   # Excludes .vscode/, __pycache__/, and data.json
└── README.md    # Project documentation
```

## What I Practiced

- Object-oriented programming (`class Expense`)
- Nested dictionaries, loops, `enumerate()`, and string formatting (`:.2f`)
- Error handling with `try / except` (`ValueError`, `FileNotFoundError`, `json.JSONDecodeError`)
- Reading and writing JSON files with `with open(...)`
- Real-world Git & GitHub workflow (feature branches, Pull Requests, merge conflict resolution, `.gitignore`)

## Future Improvements

- Delete or edit an existing expense
- Track dates for each expense
- Filter expenses or show totals per category
- Export expenses to CSV
