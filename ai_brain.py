from google import genai

client = genai.Client(api_key="AIzaSyAi4w4IR_IRCP0beQqyy-_T7tQm_zDxQvk")

def generate_ai_workflow(module, scope):

    prompt = f"""
Create a step-by-step website testing workflow.

Module: {module}
Scope: {scope}
Give numbered steps only.
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        return response.text

    except Exception:
        return f"""
1. Open website
2. Navigate to {module}
3. Perform {scope}
4. Validate UI and functions
5. Capture screenshot
6. Generate report
"""