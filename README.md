# AgentHive-AI

A multi-agent AI system that converts any goal into a structured 7-day roadmap — and adapts the plan as you make progress.

## 🐝 About
Submit a goal (e.g. "Learn web development") and AgentHive-AI breaks it into a day-by-day task plan using Google's **Gemini API**, then helps you track and adjust it as you go.

### Agents
- **Goal Agent** – cleans and formats the raw goal text
- **Planner Agent** – calls the Gemini API (`gemini-1.5-flash`) to generate a 7-day task plan with priorities and tips (falls back to a default 3-step plan if the AI call fails)
- **Tracker Agent** – marks individual tasks as completed
- **Adjuster Agent** – returns the remaining pending tasks along with priority-based suggestions

## 🔧 Tech Stack
- **Backend:** Python, Flask, Flask-CORS
- **AI:** Google Gemini API (`google-generativeai`)
- **Storage:** Local JSON file (`db.json`)
- **Frontend:** Static HTML (deployed via GitHub Pages)
- **Deployment:** Backend on Google Cloud Run

## 🔌 API Endpoints
| Endpoint | Method | Description |
|---|---|---|
| `/goal` | POST | Submit a goal, get back a 7-day task plan |
| `/complete` | POST | Mark a task as completed by its ID |
| `/adjust` | GET | Get the current adjusted plan with pending tasks |

## 🚀 Live Demo
Frontend: [dhruvika16.github.io/AgentHive-AI/](https://dhruvika16.github.io/AgentHive-AI/)

## ▶️ Run Locally
```bash
git clone https://github.com/Dhruvika16/AgentHive-AI.git
cd AgentHive-AI
pip install -r requirements.txt
export GEMINI_API_KEY="your_api_key_here"
python app.py
```

## 📄 License
Open source and free to use.
