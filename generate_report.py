import unittest
import subprocess
import sys
import re
import html
from datetime import datetime

result = subprocess.run(
    [sys.executable, "-m", "unittest", "-v", "test_g"],
    capture_output=True,
    text=True
)

output = result.stdout + "\n" + result.stderr

tests = re.findall(
    r"(test_\w+ \(test_g\.TestCaesarCipher\.\w+\)) \.\.\. (ok|FAIL|ERROR)",
    output
)

passed = sum(status == "ok" for _, status in tests)
failed = len(tests) - passed
total = len(tests)

rows = ""
for name, status in tests:
    css = "passed" if status == "ok" else "failed"
    rows += f"""
    <tr>
      <td>{html.escape(name)}</td>
      <td class="{css}">{status.upper()}</td>
    </tr>
    """

summary = f"Ran {total} tests. {passed} passed, {failed} failed."

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Caesar Cipher - Test Report</title>
<style>
body {{
    font-family: Arial, sans-serif;
    background: #f3f6fb;
    color: #243047;
    margin: 0;
    padding: 30px;
}}
.container {{
    max-width: 950px;
    margin: auto;
    background: white;
    padding: 30px;
    border-radius: 12px;
    box-shadow: 0 4px 18px #00000012;
}}
h1 {{ color: #172554; }}
.subtitle {{ color: #64748b; }}
.cards {{
    display: flex;
    gap: 15px;
    flex-wrap: wrap;
    margin: 25px 0;
}}
.card {{
    flex: 1;
    min-width: 130px;
    padding: 20px;
    background: #f1f5f9;
    border-radius: 9px;
}}
.number {{ font-size: 30px; font-weight: bold; }}
.passed {{ color: #15803d; font-weight: bold; }}
.failed {{ color: #dc2626; font-weight: bold; }}
table {{
    width: 100%;
    border-collapse: collapse;
    margin-top: 20px;
}}
th, td {{
    padding: 13px;
    text-align: left;
    border-bottom: 1px solid #e2e8f0;
}}
th {{ background: #eaf0f8; }}
.footer {{
    margin-top: 25px;
    color: #64748b;
    font-size: 13px;
}}
</style>
</head>
<body>
<div class="container">
<h1>Caesar Cipher Testing Report</h1>
<p class="subtitle">Automated Unit Testing Report</p>

<div class="cards">
  <div class="card">
    <div>Total Tests</div>
    <div class="number">{total}</div>
  </div>
  <div class="card">
    <div>Passed</div>
    <div class="number passed">{passed}</div>
  </div>
  <div class="card">
    <div>Failed</div>
    <div class="number failed">{failed}</div>
  </div>
</div>

<h2>Test Case Details</h2>
<table>
<tr><th>Test Case</th><th>Status</th></tr>
{rows}
</table>

<h2>Execution Summary</h2>
<p>{html.escape(summary)}</p>
<p class="passed">{'ALL TESTS PASSED' if result.returncode == 0 and total == 17 else 'CHECK TEST RESULTS'}</p>

<div class="footer">
Generated: {datetime.now().strftime("%d %B %Y, %I:%M:%S %p")}<br>
Project: Caesar Cipher | Framework: Python unittest
</div>
</div>
</body>
</html>
"""

with open("test-report.html", "w", encoding="utf-8") as file:
    file.write(page)

print("HTML report created: test-report.html")
print(summary)
print("Test command exit code:", result.returncode)
