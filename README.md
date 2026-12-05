A Python-based cybersecurity and data science tool that analyzes suspicious website URLs using lexical security features and risk scoring to detect potential phishing attacks.

## Features
* Extracts key URL security indicators (URL length, domain dot count, @ symbols, hyphens, IP-based hosts, and HTTPS usage).
* Evaluates link risk levels in real time (LOW RISK vs. HIGH RISK).

## Tech Stack
* *Language:* Python 3
* *Libraries:* urllib.parse, re

## How to Run
1. Clone this repository:
   bash
   git clone https://github.com

2. Navigate to the folder and run the script:
   bash
   cd phishing-url-detector
   python detector.py
