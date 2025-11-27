# Thinking Partner - Life Coach Agent

A comprehensive AI-powered life coach agent built with Google's Agent Development Kit (ADK) that helps users set goals, track habits, reflect on emotional patterns, stay accountable, and manage schedules.

## 🎯 Features

The Thinking Partner agent provides a complete life coaching experience with the following capabilities:

### 📋 Schedule Management
- Add, view, update, and delete calendar events
- Check for scheduling conflicts
- Manage reminders and event details

### 🎯 Goal Planning & Task Decomposition
- Create meaningful goals with automatic task breakdown
- Track progress on goals and tasks
- Update task status and celebrate completions

### 📊 Habit Tracking & Analysis
- Log daily habit completions
- Analyze habit adherence and trends
- Get insights on habit consistency over time

### 💭 Emotional Reflection & Pattern Detection
- Log emotional reflections with intensity ratings
- Analyze emotional patterns over time
- Identify most common emotions and trends

### ✅ Accountability Monitoring & Nudges
- Monitor progress on goals, tasks, and habits
- Send proactive nudges and encouragement
- Provide accountability status updates

### 💬 Natural Chatbot Conversations
- Engage in warm, supportive conversations
- Provide actionable advice on personal development
- Answer questions and celebrate achievements

## 🚀 Getting Started

### Prerequisites

- Python 3.11 or higher
- Google ADK installed: `pip install google-adk`
- Google API Key for Gemini (get one from [Google AI Studio](https://aistudio.google.com/apikey))

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd LifeCoach
   ```

2. **Install dependencies**
   ```bash
   pip install google-adk
   ```

3. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```bash
   GOOGLE_API_KEY=your_api_key_here
   GOOGLE_CLOUD_PROJECT=your_project_id  # Optional
   ```
   
   **⚠️ Important**: The `.env` file is already in `.gitignore` and will not be committed to the repository.

4. **Configure Google Cloud credentials** (Optional)
   
   For Vertex AI deployment, you can either:
   - Use `gcloud auth application-default login`
   - Or place `gcloud_credentials.json` in the project root (also in `.gitignore`)

### Running the Agent

1. **Open the notebook**
   ```bash
   jupyter notebook demo_notebook.ipynb
   ```

2. **Run the cells in order**
   - Section 1: Setup - Configure environment and credentials
   - Section 2: Install ADK - Ensure ADK is installed
   - Section 3: Create Agent - Generate the thinking_partner_agent
   - Section 4: Launch ADK Web UI - Start the web interface

3. **Access the ADK Web UI**
   - Local: `http://localhost:8000/dev-ui/`
   - Select "thinking_partner_agent" from the dropdown
   - Create a new session and start chatting!

## 📁 Project Structure

```
LifeCoach/
├── demo_notebook.ipynb          # Main notebook with setup and agent creation
├── thinking_partner_agent/       # Thinking Partner agent implementation
│   ├── agent.py                  # Agent definition with all tools
│   └── __init__.py               # Package initialization
├── sample_agent/                 # Sample agent for reference
│   ├── agent.py
│   └── __init__.py
├── home_automation_agent/        # Home automation agent example
│   ├── agent.py
│   └── __init__.py
├── .env                          # Environment variables (not in git)
├── .gitignore                    # Git ignore rules
└── README.md                     # This file
```

## 🛠️ Agent Configuration

The Thinking Partner agent uses:
- **Model**: `gemini-2.5-flash-lite` (configurable via `GEMINI_MODEL` environment variable)
- **Framework**: Google ADK (Agent Development Kit)
- **Tools**: 14 tools covering all life coaching features

### Available Models

You can switch models by setting the `GEMINI_MODEL` environment variable in your `.env` file:
- `gemini-2.5-flash-lite` (default, recommended)
- `gemini-2.0-flash-exp`
- `gemini-1.5-pro`

## 🔒 Security

All sensitive files are protected and will **not** be committed to git:

- ✅ `.env` - Contains API keys and secrets
- ✅ `gcloud_credentials.json` - Google Cloud credentials
- ✅ `*.json` - All JSON files (except sample configs)
- ✅ `__pycache__/` - Python cache files
- ✅ `.venv/` - Virtual environment

**Never commit API keys or credentials to the repository!**

## 💡 Usage Examples

### Example Conversations

**Goal Setting:**
```
User: "I want to learn Spanish in 6 months"
Agent: Creates goal with task breakdown and tracks progress
```

**Habit Tracking:**
```
User: "I meditated today"
Agent: Logs the habit and provides adherence metrics
```

**Schedule Management:**
```
User: "Add a meeting tomorrow at 2pm"
Agent: Adds event to schedule and checks for conflicts
```

**Accountability Check:**
```
User: "How am I doing?"
Agent: Provides status on goals, tasks, and habits with encouragement
```

## 🧪 Testing

The agent can be tested directly in the ADK Web UI:

1. Launch the ADK Web UI (see "Running the Agent" above)
2. Select "thinking_partner_agent"
3. Create a new session
4. Try various prompts to test all features
5. Check the "Trace" tab to see execution traces

## 📊 Agent Tools

The Thinking Partner agent includes 14 tools:

**Schedule Management (5 tools):**
- `add_schedule_event` - Add new events
- `get_schedule` - View schedule
- `update_schedule_event` - Modify events
- `delete_schedule_event` - Remove events
- `check_conflicts` - Detect scheduling conflicts

**Goal Planning (3 tools):**
- `create_goal` - Create goals with task breakdown
- `get_goals` - Retrieve goals
- `update_goal_progress` - Update task status

**Habit Tracking (2 tools):**
- `log_habit` - Log habit completions
- `get_habit_metrics` - Analyze habit data

**Emotional Reflection (2 tools):**
- `log_emotional_reflection` - Log emotions
- `analyze_emotional_patterns` - Pattern analysis

**Accountability (2 tools):**
- `check_accountability` - Status check
- `send_accountability_nudge` - Send encouragement

## 🚀 Deployment

### Local Development
The agent runs locally using the ADK Web UI. See "Running the Agent" above.

### Vertex AI Agent Engine
For production deployment to Vertex AI:

1. Set up Google Cloud Project
2. Enable Vertex AI API
3. Configure credentials
4. Use `adk deploy` command (see ADK documentation)

## 📝 Notes

- The agent uses in-memory storage (data is not persisted between sessions)
- For production use, consider implementing persistent storage
- The agent is designed to be warm, empathetic, and supportive
- All tool calls are logged and visible in the ADK Web UI Trace tab

## 🤝 Contributing

This is a demo project. Feel free to:
- Extend the agent with additional tools
- Improve the conversation quality
- Add persistent storage
- Enhance the UI experience

## 📄 License

This project is for demonstration purposes.

## 🙏 Acknowledgments

- Built with [Google ADK](https://google.github.io/adk-docs/)
- Uses [Gemini](https://ai.google.dev/) models
- Inspired by life coaching and personal development principles

---

**Happy coaching! 🎯✨**

