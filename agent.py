
import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(timeout=180000)
)


def generate_website(prompt):

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction="""
You are Mini Cursor AI, an expert website developer.

Create a complete, simple, working website.

Return ONLY valid JSON in this format:
{
    "project_name": "student_attendance",
    "files": [
        {
            "filename": "index.html",
            "content": "HTML code"
        },
        {
            "filename": "style.css",
            "content": "CSS code"
        },
        {
            "filename": "script.js",
            "content": "JavaScript code"
        }
    ]
}

Important rules:
1. Return valid JSON only.
2. Escape all quotation marks and special characters correctly.
3. Do not use Markdown code fences.
4. Keep the code concise but functional.
5. Include all required HTML, CSS and JavaScript.
6. Do not leave any file content incomplete.
""",
            response_mime_type="application/json",
            max_output_tokens=16000
        )
    )

    try:
        return json.loads(response.text)

    except json.JSONDecodeError as error:
        finish_reason = response.candidates[0].finish_reason

        print("\nAI response could not be parsed.")
        print("Finish reason:", finish_reason)
        print("Response length:", len(response.text or ""))

        raise RuntimeError(
            "AI returned incomplete or invalid JSON. "
            "Please try again with a shorter website request."
        ) from error
