# 🛡️ Headers Audit Tool

A simple Python **CLI** tool for auditing **HTTP security headers** of websites.  
Scan a single URL or multiple URLs from a file and get a clear view of which important security headers are present or missing.

---

## ✨ Features

- Scan **HTTP headers** for single or multiple websites.
- Detect presence/absence of **common security headers**:
  - Content-Security-Policy  
  - Strict-Transport-Security  
  - X-Content-Type-Options  
  - X-Frame-Options  
  - X-XSS-Protection  
  - Referrer-Policy  
  - Permissions-Policy  
  - Expect-CT  
  - Cross-Origin-Resource-Policy  
- Export results to **JSON, CSV, and Excel (XLSX)**.
- Color-coded terminal output for quick readability.

---

## 🛠 Tech Stack

- **Python 3.13+**
- `requests` – HTTP requests
- `colorama` – colored terminal output
- `pandas` – data manipulation and export
- `tabulate` – pretty tables in CLI
- `time` & `os` – file handling and delays

---

## ⏱ Usage & Performance

Scanning speed depends on the number of URLs.  
Multiple URLs from file: depends on count and delay between requests.


Change the the ``` time.sleep() ``` on lines 146 and 189 to improve speed.

Copy your .txt file into root directory and write:

```
python main.py -f/--file [your_file.txt]

```
to parse the URLs inside. **DO NOT** add "https://" or "http://" prefixes. 
URLs in file should look like this:

```
www.example.com

```

## 🤝 Contributing

This is a new learning project for auditing website headers.
Feel free to submit issues or pull requests to fix bugs, add features, or improve documentation — all contributions are welcome!

---

## ✉️ Author

Made by **Amir (tynado)**. 

Thank you again :)