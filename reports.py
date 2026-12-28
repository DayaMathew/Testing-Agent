from datetime import datetime

def generate_report(url, module, scope, browser, status):

    now = datetime.now()

    return f"""
AI TESTING AGENT REPORT

Date: {now}

URL: {url}
Module: {module}
Scope: {scope}
Browser: {browser}

Final Result:
{status}
"""