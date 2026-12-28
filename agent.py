from reports import generate_report
from tools import universal_test
from ai_brain import generate_ai_workflow


def run_agent(url, module, scope, browser):

    # AI generates workflow dynamically
    workflow = generate_ai_workflow(module, scope)

    # Selenium tests website
    result = universal_test(url)

    m = module.lower()

    # Add contextual meaning if no error
    if "❌" not in result["status"]:

        if "login" in m:
            result["status"] += " | Login checks"

        elif "register" in m:
            result["status"] += " | Registration checks"

        elif "dashboard" in m:
            result["status"] += " | Dashboard checks"

        else:
            result["status"] += " | Generic checks"

    # Generate report
    report = generate_report(
        url, module, scope, browser, result["status"]
    )

    result["workflow"] = workflow
    result["report"] = report

    return result




