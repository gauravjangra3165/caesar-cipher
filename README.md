# Caesar Cipher

A Python-based Caesar Cipher encryption and decryption application with automated unit testing using Python's `unittest` framework.

## Project Overview

The Caesar Cipher is a classical encryption technique in which each letter in a message is shifted by a specified number of positions in the alphabet.

This project allows users to encrypt and decrypt messages using a user-defined key through a simple menu-driven interface.

## Features

- Encrypt text using a Caesar Cipher.
- Decrypt encrypted messages.
- Support for uppercase and lowercase letters.
- Preserve special characters.
- Handle large and negative shift values.
- Validate user-provided encryption keys.
- Menu-driven interface.
- Automated unit testing with 17 test cases.
- HTML-based testing report.

## Project Structure

```text
caesar-cipher/
│
├── README.md
├── g.py
├── test_g.py
├── generate_report.py
├── test-report.html
└── test-report.txt
```

## Requirements

- Python 3.x
- Visual Studio Code (recommended)

No external Python packages are required.

## How to Run

Clone the repository:

```bash
git clone https://github.com/gauravjangra3165/caesar-cipher.git
```

Navigate to the project directory:

```bash
cd caesar-cipher
```

Run the application:

```bash
python g.py
```

## Running Automated Tests

This project uses Python's built-in `unittest` framework.

Execute all test cases using:

```bash
python -m unittest -v test_g
```

### Testing Results

| Metric | Result |
|---|---:|
| Total test cases | 17 |
| Passed | 17 |
| Failed | 0 |
| Overall status | PASS |

### Test Cases Include

1. Basic encryption
2. Basic decryption
3. Uppercase encryption
4. Mixed-case encryption
5. Special character handling
6. Large encryption key
7. Key value 26
8. Negative encryption key
9. Empty string handling
10. Encryption-decryption round trip
11. Valid key input
12. Invalid non-numeric key input
13. Out-of-range key input
14. Main menu quit option
15. Invalid menu option
16. Main menu encryption
17. Main menu decryption

## Generate HTML Testing Report

Generate the HTML report by running:

```bash
python generate_report.py
```

Open `test-report.html` in your browser to view the detailed testing results.

The report displays:
- Total test cases
- Passed test cases
- Failed test cases
- Individual test case statuses
- Execution summary

## Technologies Used

- Python
- Python unittest
- HTML
- CSS
- Git and GitHub

## Author

**Gaurav Jangra**

GitHub: https://github.com/gauravjangra3165

---

*This project demonstrates basic Python programming, encryption and decryption logic, automated software testing, and test report generation.*
