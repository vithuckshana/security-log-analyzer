# 🛡️ Security Log Analyzer

A beginner-friendly cybersecurity project built with Python.

This tool analyzes a log file, detects failed login attempts, identifies IP addresses with multiple failed logins, and generates a security report.

---

## 🚀 Features

- Read log files
- Detect failed login attempts
- Extract IP addresses
- Count failed login attempts per IP
- Detect possible brute-force attacks
- Generate a security report (`security_report.txt`)

---

## 📂 Project Structure

```
security-log-analyzer/
│
├── log_analyzer.py
├── sample.log
├── security_report.txt
├── README.md
└── screenshots/
```

---

## ▶️ How to Run

Clone the repository:

```bash
git clone <repository-url>
```

Move into the project folder:

```bash
cd security-log-analyzer
```

Run the program:

```bash
python log_analyzer.py
```

---

## 📄 Sample Output

```
===== Failed Login Report =====

192.168.1.25 → 3 failed login(s)
192.168.1.40 → 1 failed login(s)

===== Brute Force Detection =====

🚨 ALERT: Possible brute-force attack from 192.168.1.25
```

---

## 🛠️ Technologies Used

- Python 3
- File Handling
- Dictionaries
- Functions
- String Manipulation

---

## 📚 What I Learned

- Reading files in Python
- Working with dictionaries
- Building reusable functions
- Detecting suspicious login activity
- Generating security reports

---

## 📸 Screenshot

![Program Output](screenshots/output.png)

## ⚠️ Disclaimer

This project was created for educational purposes to learn Python and cybersecurity concepts.