 # Security Automation Toolkit

A Python-based security automation project built to support security investigations and basic asset visibility workflows.

## Features

### 1. IP Enrichment Tool
Takes an IP address, queries a public geolocation/intelligence API, and generates a clean JSON report with:
- Country
- Region
- City
- ISP
- Organization
- AS number
- Timezone

### 2. Port Check Tool
Performs a controlled check of a small set of common ports on a host and saves the results in JSON format.

### 3. Failed Login Analyzer
Processes sample authentication logs, identifies failed login attempts, counts suspicious activity by IP and user and generates a structured JSON report for investigation workflows.

## Project Structure

```bash
security-automation-toolkit/
│
├── src/
│   ├── ip_enrichment.py
│   └── port_check.py
|   └── failed_login_analyzer.py
│
├── outputs/
│
├── README.md
└── .gitignore

---
## How to Run

## Install dependency
   
   pip install requests

## Run IP Enrichment
   
   python src/ip_enrichment.py

## Run Port Check
   
   python src/port_check.py
   python src/failed_login_analyzer.py

---
## Example Outputs

Reports are saved inside the outputs/ folder as JSON files.

---

## Why I Built This

I built this project to strengthen my hands-on skills in security automation, API usage, structured reporting, and Python-based tooling for cybersecurity workflows.
