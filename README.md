# Log Analyzer (Task B)

## Project Overview

This project is a Python-based Log Analyzer built as part of the internship technical round.

The program reads a structured log file and provides useful insights such as:

- Total number of log entries
- Count per log level (INFO, WARN, ERROR)
- Top 3 most frequent ERROR messages
- Errors grouped per minute
- Graceful handling of malformed lines

---

## How to Run the Project

### Requirements
- Python 3.x installed

### Steps

1. Make sure `main.py` and `sample.log` are in the same folder.
2. Open terminal inside the project folder.
3. Run:

```
python main.py
```

On Mac/Linux:

```
python3 main.py
```

---

## Example Input (sample.log)

```
2026-01-21T10:05:12Z | ERROR | Database connection failed
2026-01-21T10:05:15Z | INFO | Retry attempt started
2026-01-21T10:06:00Z | ERROR | Database connection failed
2026-01-21T10:06:30Z | WARN | Slow response detected
2026-01-21T10:07:10Z | ERROR | Timeout occurred
2026-01-21T10:07:20Z | ERROR | Timeout occurred
Malformed line here
```

---

## Example Output

```
------ LOG ANALYSIS ------

Malformed lines skipped: 1

Total valid log entries: 6

Count per log level:
ERROR: 4
INFO: 1
WARN: 1

Top 3 ERROR messages:
Database connection failed -> 2 times
Timeout occurred -> 2 times

Errors per minute:
2026-01-21 10:05:00+00:00 -> 1 errors
2026-01-21 10:06:00+00:00 -> 1 errors
2026-01-21 10:07:00+00:00 -> 2 errors
```

---

## Assumptions Made

- Log format is strictly: `timestamp | level | message`
- Timestamp follows ISO 8601 format (e.g., 2026-01-21T10:05:12Z)
- Supported log levels include INFO, WARN, and ERROR
- Malformed or invalid lines are skipped and counted

---

## Design Decisions

- Used Python dictionaries to store structured log entries.
- Used `datetime` module for timestamp parsing and time-based grouping.
- Used `collections.Counter` to efficiently count log levels and error frequency.
- Separated logic into modular functions for clarity and maintainability:
  - Log parsing
  - Statistics calculation
  - Error grouping
  - Filtering
- Handled malformed lines gracefully without stopping execution.

---

## AI Usage Disclosure

AI tools (ChatGPT) were used as guidance for:

- Reviewing project structure
- Improving code organization
- Identifying potential edge cases
- Refining documentation clarity

All core logic including:
- Parsing implementation
- Timestamp handling
- Error grouping
- Testing and verification

was implemented, reviewed, and fully understood by me.

---
