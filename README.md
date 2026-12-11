# XSS Scanner - Educational Purpose

## Overview
This repository contains an enhanced Cross-Site Scripting (XSS) scanner designed for **educational purposes only**. The tool is intended for learning about web security vulnerabilities and should only be used in authorized testing environments with proper permission.

## Features
- **Website crawling** to discover all reachable links
- **Form-based XSS testing** - Injects payloads into HTML form fields
- **URL parameter XSS testing** - Tests query parameters for reflected XSS
- **Bilingual reporting** - Results displayed in both Arabic and English
- **Educational warnings** - Clear disclaimers about proper usage
- **Error handling** - Graceful failure with informative messages

## Warning
⚠️ **Educational Purpose Only**

This tool is for educational purposes only. Use only in authorized testing environments with proper permission.

Unauthorized testing of websites or systems is illegal and unethical. Always obtain explicit permission before testing any target.

## Usage

### Prerequisites
```bash
pip install requests beautifulsoup4
```

### Running the Scanner
```bash
python vulnerability_scanner.py
```

or

```bash
python scanner.py http://your-target-url.com
```

### Educational Use Cases
- Learning about XSS vulnerability mechanisms
- Understanding form-based XSS testing
- Studying URL parameter reflection
- Exploring web security concepts in controlled environments

## Repository Structure
```
xss-scanner-educational/
├── scanner.py              # Enhanced XSS Scanner Module
├── vulnerability_scanner.py # Complete Scanner Script
├── README.md               # This file
├── .gitignore              # Git ignore rules
├── LICENSE                 # MIT License
└── requirements.txt        # Dependencies
```

## License
This project is licensed under the **MIT License** - see the LICENSE file for details.

## Educational Notice
This tool is designed for learning about web security concepts. Always:
- Obtain proper authorization before testing any system
- Report findings responsibly to the appropriate parties
- Practice in legal, authorized environments only
- Focus on understanding vulnerabilities, not exploiting them maliciously

## Contact
For educational purposes or questions about this tool, please refer to the documentation above and ensure compliance with all applicable laws and regulations.