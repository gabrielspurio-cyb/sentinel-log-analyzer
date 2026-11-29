# Sentinel Log Analyzer

Python script for parsing authentication log files, tracking login outcomes, detecting repeated failed login attempts by source IP, and generating a summary alert report.

## Features

- Reads log entries from an external log file (`sample_auth.log`)
- Extracts source IP addresses (`IP=...`) and event statuses (`STATUS=...`)
- Counts `LOGIN_FAILED`, `LOGIN_SUCCESS`, and unrecognized events (`DESCONHECIDO`)
- Tracks failed login attempts per IP address and flags potential brute-force activity when a threshold is reached (`>= 3` failed attempts by default)
- Prints a formatted summary to the terminal and writes it to `alert_report.txt`

## Project Structure

- `log_analyzer.py` — log parser, per-IP failure counter, and report generator
- `sample_auth.log` — sample authentication log dataset for testing
- `alert_report.txt` — generated output report (created when running `log_analyzer.py`)
- `.gitignore` — Git ignore rules

## Usage

Run the analyzer from the project directory:

```bash
python3 log_analyzer.py
