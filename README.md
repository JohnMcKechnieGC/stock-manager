# Equipment Stock Manager

A small baseline application for second-year T Level Digital Software
Development students studying Content Area 6: Implement a solution using at
least two appropriate languages. It is the starting point for a subsequent
practical exercise on twelve-factor application principles.

## Requirements

- Python 3.10 or later.
- Streamlit for the user interface (the only direct third-party dependency).
- SQLite, accessed using Python's built-in `sqlite3` module, and SQL for storage.

Python and Streamlit are assumed to be installed on classroom computers.
Normal use works locally without internet access, external services,
credentials or administrator privileges.

`requirements.txt` pins Streamlit to 1.54.0. Its
[published package metadata](https://pypi.org/project/streamlit/1.54.0/)
declares support for Python 3.10 and later. The pin provides a reproducible
installation target; a working existing classroom installation does not need
to be changed just to match it.

If Streamlit is missing, install the dependency from the project directory in
an unrestricted environment with internet access:

```bash
python -m pip install -r requirements.txt
```

## Run the application

Open a terminal in the project directory containing `app.py` and run:

```bash
python -m streamlit run app.py
```

Open the local address shown in the terminal if a browser does not open
automatically. Stop the application with Ctrl+C in the terminal.

The application automatically creates `stock.db` and the `equipment` table
when required. No separate database setup command is needed. The database
starts empty, and saved records persist between application restarts.
Always start from the same project directory to use the same database.
The database contains runtime data and is excluded from version control.

## Using the application

Enter an **Equipment name** and a whole-number **Quantity** of zero or more,
then select **Add equipment**. Names must contain at least one non-whitespace
character; leading and trailing whitespace is removed before saving.

**Current stock** displays the saved records in name order with quantities
and text statuses. Quantities below 10, including zero, show **Low stock**.
Quantities of 10 or more show **In stock**. The **Low-stock items** metric
counts equipment records below 10, rather than adding their quantities.
The application displays feedback after submissions and a clear message if
a database operation fails.

Use fictional test data only. Enter these records manually into an empty
database:

| Equipment name | Quantity |
|---|---:|
| Keyboard | 12 |
| Monitor | 4 |
| Mouse | 6 |
| Headset | 15 |
| Webcam | 10 |

After these five records have been added once, **Low-stock items** should be
**2**: Monitor and Mouse are below the threshold.

## Project files

| File | Responsibility |
|---|---|
| `app.py` | Displays the Streamlit interface and coordinates validation, storage and stock display. |
| `database.py` | Creates the table, inserts records and retrieves records using SQLite and SQL. |
| `stock_service.py` | Validates names, classifies stock and counts low-stock records. |
| `requirements.txt` | Declares the Streamlit dependency. |
| `.gitignore` | Excludes runtime databases, local environments and other generated files. |

This is an intentionally simple educational baseline. The later practical
exercise builds on this starting point.
