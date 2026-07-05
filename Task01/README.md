# Prompting Basics Playground ✨

**AlgoHub Internship - Task 01**
**Developed by:** Sudais Jamal

A Streamlit web application that demonstrates the impact of prompt engineering by comparing how the `gemini-2.5-flash` model responds to vague versus highly specific instructions. 

## 🚀 Deployment & Demo
* **Live App URL:** `[Paste Streamlit URL here after deployment]`
* **Demo Video:** `[Paste YouTube/Drive link here]`

---

## 🛠️ Installation Guide

Follow these steps to run the application locally.

**1. Clone the repository:**
`git clone [Paste your GitHub repo URL here]`
`cd Task01`

**2. Create and activate a virtual environment:**
*On Linux (Kali/Ubuntu) or macOS:*
`python3 -m venv venv`
`source venv/bin/activate`

**3. Install dependencies:**
`pip install -r requirements.txt`

**4. Configure the API Key:**
Create a `.streamlit` folder in the project root and add a `secrets.toml` file:
`GEMINI_API_KEY = "your_google_gemini_api_key_here"`

**5. Run the application:**
`streamlit run app.py`

---

## 💡 Sample Prompts & Outputs

### Scenario: Creating a Python Web App
To test the playground, paste the following prompts into their respective boxes:

**Vague/Basic Prompt (Column 1):**
> "Write a python script for a website."

*Expected Output:* A generic, high-level explanation of Python web frameworks with a very basic, unstyled "Hello World" snippet.

**Specific/Detailed Prompt (Column 2):**
> "Act as an expert Python developer. Write a complete, single-file Flask web app that includes a route for a homepage, connects to a local SQLite database, and returns a JSON response of users. Include comments explaining the code."

*Expected Output:* A structured, modular script with database initialization, routing, JSON formatting, and clear developer comments.

---

## 📸 Results & Screenshots

![App Screenshot](screenshot.png) 
*Caption: Side-by-side comparison of the Gemini model processing the basic vs. specific prompt.*

---

## 📂 Project Structure

- `app.py`: Main Streamlit application logic
- `requirements.txt`: Python dependencies
- `README.md`: Project documentation (this file)
- `.gitignore`: Ignored files for security and cleanliness
- `.streamlit/secrets.toml`: API key configuration
