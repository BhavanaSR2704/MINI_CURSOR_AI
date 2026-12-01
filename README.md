# Mini Cursor AI 🚀

## About the Project

Mini Cursor AI is a Python-based AI website builder developed as part of my learning journey in Generative AI.

It allows users to enter a simple prompt, and using Google's Gemini API, it generates website code and automatically creates the required project files.

## Technologies Used
- Python
- Google Gemini API
- HTML
- CSS
- JavaScript

## Project Files

- **main.py** – Takes user instructions and manages the application.
- **agent.py** – Connects to Gemini API and generates website code.
- **tools.py** – Creates folders and files automatically.
- **.env** – Stores the API key securely.

## How It Works

1. Enter a website requirement in the terminal.
2. Gemini AI generates the required code.
3. Python processes the generated response.
4. Project folders and files are created automatically.
5. Open the generated website in a browser.

## Example Prompt

```text
Create a student attendance management website
with add, view, and delete student features.
```

## Installation

1. Clone the repository.
2. Install the required packages:

```bash
pip install google-genai python-dotenv
```

3. Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key
```

4. Run the application:

```bash
python main.py
```

## Learning Outcomes

- Generative AI and API integration.
- Python automation.
- JSON response handling.
- Automatic file and folder creation.

## Developed By

Bhavana

Built as a hands-on learning project to explore Python and Generative AI.
