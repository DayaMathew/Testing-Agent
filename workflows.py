def get_workflow(module):

    m = module.lower()

    if m == "login":
        return """
1. Open website
2. Enter username
3. Enter password
4. Click login
5. Verify response
"""

    elif "strategy" in m:
        return """
1. Login to app
2. Open Strategy Builder
3. Create strategy
4. Save strategy
5. Validate output
"""

    else:
        return """
1. Open website
2. Inspect page
3. Count elements
4. Generate report
"""