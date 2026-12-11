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
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------                                                                      ---FEEDBACK---
*This project demonstrates basic Python programming, encryption and decryption logic, automated software testing, and test report generation.*
# Bite Check – User Testing Feedback

## Project Used for Testing

**Project:** Caesar Cipher  
**Repository:** `caesar-cipher`  
**Language:** Python  
**Description:** A lightweight Python utility for encrypting and decrypting messages using the Caesar cipher with a custom shift key.

The repository includes the main Python program (`g.py`), unit tests (`test_g.py`), and generated test reports (`test-report.html` and `test-report.txt`).

## 1. What worked?

- The Caesar Cipher project was a useful, familiar codebase to evaluate a testing tool because I understand its basic encryption and decryption logic.
- The project already has a test file and test reports, giving me a basis for comparing testing results.
- Bite Check's proposed workflow is straightforward to understand: install the tool, run it inside a repository, and inspect the generated HTML report.

## 2. What didn't work?

- I have not completed a full Bite Check run yet, so I cannot fairly report a broken feature or a false positive.
- I still need to compare its findings with the actual behavior of my Caesar Cipher code.

## 3. Where did you get stuck?

- The main thing I need to verify is the installation and first run on my Windows setup.
- I also need to locate and inspect the generated `bite_proof/report.html` report and understand how each finding is explained.

## 4. What almost made you quit?

- A testing tool is difficult to evaluate if its report does not clearly explain what was changed, which test detected the problem, and why the result matters.
- I would need clear instructions and actionable error messages if installation or the first run failed.

## 5. Would you use it on something real?

Potentially, yes. I would consider using it on Python projects that already have tests, especially when I want to check whether tests detect regressions rather than merely pass on the current code.

Before relying on it, I would want to verify its findings manually and check that it does not report misleading results.

## 6. Compared to what you use now

My current project has ordinary unit tests and generated HTML/text test reports. Bite Check appears to offer a different kind of check by testing whether existing tests notice when a fix is removed.

I have not completed a direct comparison yet, so I cannot say whether it is more useful or accurate than my existing test workflow.

## 7. My setup

- **Operating system:** Windows 11
- **Programming language:** Python
- **Project:** Caesar Cipher
- **Test file:** `test_g.py`
- **Installation method:** Not yet confirmed
- **Python version:** To be recorded
- **Test runner:** To be confirmed from the project configuration

## Testing status

**Status: Initial feedback drafted; Bite Check execution and report review are still pending.**

To complete this feedback, I need to:

1. Install Bite Check using `python -m pip install bite-check` (or the installation method in its README).
2. Run `bite --free` from the Caesar Cipher repository.
3. Open `bite_proof/report.html`.
4. Compare the report's findings with the code and existing tests.
5. Update this README with the actual results, including any real issues, false positives, or installation problems.

---

*This feedback distinguishes what is known about the project from what still needs to be tested. It should be updated after completing the Bite Check trial.*

