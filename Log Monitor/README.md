This is a simple cybersecurity log analysis tool written in Python.

It scans security log files and detects suspicious login activity such as possible brute-force attacks.

---

## Features

- Detects repeated failed login attempts
- Flags suspicious IP addresses
- Tracks successful logins
- Generates a basic security report

---

## Technologies Used

- Python 3
- File parsing
- Dictionaries / defaultdict
- Basic cybersecurity detection logic

---

## How to Run

1. Clone the repository
2. Place your log entries inside `security_log.txt`
3. Run:

```bash
python main.py
```

---

## Example Detection

If an IP exceeds the failed login threshold:

```text
[ALERT] Possible brute-force attack detected!
```

---

## Future Improvements

- Timestamp analysis
- CSV report exporting
- Threat scoring
- Flask dashboard
- Real-time monitoring
- SIEM-style alerting

---

## Author

Created as a cybersecurity portfolio project.