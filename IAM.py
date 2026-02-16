import json

# 1. Load the JSON file
try:
    with open('users.json', 'r') as file:
        users = json.load(file)
except FileNotFoundError:
    print("Error: 'users.json' file not found. Please ensure the file is in the correct directory.")
except json.JSONDecodeError:
    print("Error: 'users.json' contains invalid JSON. Please check the file format.")

print("--- Cloud Security Audit Report ---")

#Loop through each user and check for security issues
for user in users:
    username = user['name']

    #1. Check for admin access. Interns should not have admin access.
    if "intern" in username and user ['role'] == 'admin':
        print(f"Security Issue: {username} is an intern but has administrator privileges.")
    
    #2. If user is an admin, check if they have MFA enabled. If not, it's a security risk.
    if user['role'] == 'admin' and user['mfa_enabled'] == False:
        print(f'High Security Risk!!!!: {username} is an administrator but does not have MFA enabled.')
    
    #3. Check for users with no activity in the last 90 days. These accounts should be reviewed and possibly removed.
    if user['last_login_days'] > 90:
        print(f"Security Issue: {username} has not been active for over 90 days. Consider reviewing or removing this account.")

print("--- End of Audit Report ---")

with open('audit_report.txt', 'w') as report:
    report.write("--- Cloud Security Audit Report ---\n")
    for user in users:
        username = user['name']
        if "intern" in username and user ['role'] == 'admin':
            report.write(f"Security Issue: {username} is an intern but has administrator privileges.\n")
        if user['role'] == 'admin' and user['mfa_enabled'] == False:
            report.write(f'High Security Risk!!!!: {username} is an administrator but does not have MFA enabled.\n')
        if user['last_login_days'] > 90:
            report.write(f"Security Issue: {username} has not been active for over 90 days. Consider reviewing or removing this account.\n")
        

print("\n Security Report has been generated successfully. Check 'audit_report.txt' for details.")
