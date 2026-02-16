**Project Documentation: IAM Policy Validator & Automation Tool**


**Project Overview**

This project is a specialized automation tool designed to manage and validate Identity and Access Management (IAM) policies. The script ensures that access controls follow the "Principle of Least Privilege" (PoLP) and identifies misconfigurations that could lead to unauthorized data exposure. This project was developed as an addition to one of the tasks I had during my internship in regard to handling users who either had inactive accounts, or the wrong privileges..


**Technical Specifications**

Language: Python 3.x


Library: json, os


Data Format: JSON


Environment: macOS / VS Code


Output: Validated policy files and terminal-based compliance reports


**Core Features**

Implements logic to identify and flag dormant identities (>90 days), reducing the organization's attack surface.


Audits user security configurations to ensure Multi-Factor Authentication (MFA) is active, mitigating credential-stuffing risks.


Least Privilege Auditing: Analyzes users blocks to ensure they are granted only the minimum necessary permissions required for their roles.


Persistent Compliance Reporting: Outputs a summary documentation highlighting flagged "High Risk" permissions for immediate administrative review.


**Usage Instructions**

Initialize the project directory within the VS Code terminal.


Place the target IAM policy file (e.g., users.json) into the input folder.


Execute the script: python3 IAM.py


Review the output.


Check the generated report for formatted breakdown of the results.



