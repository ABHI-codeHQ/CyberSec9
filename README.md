# CyberSec9
Cyber Security Project: Reflected (XSS) Vulnerability Analysis

Overview:
This project documents the identification and remediation of a Stored XSS vulnerability in a simulated web environment. 

Vulnerability Analysis:
The application fails to sanitize user-supplied data in the `name` parameter. By injecting malicious script tags, an attacker can execute arbitrary JavaScript in the victim's browser session.

Proof of Concept:
1.Vulnerable Code:  [vulnerable_app.py](vulnerable_app.py)
2.Execution: The application accepts input via the URL parameter `?name=`. 
3.Observation: Injecting `<script>alert(document.cookie)</script>` triggers an execution, demonstrating session data leakage.

### Remediation
To fix this, I implemented server-side output encoding using Jinja2’s automatic escaping and confirmed that the script tag is now rendered as harmless text.

### Tools Used
* Python (Flask)
* Browser Developer Tools