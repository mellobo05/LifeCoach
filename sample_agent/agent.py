"""
sample_agent/agent.py
A simple ADK-style Life Coach agent using gemini-2.5-flash-lite (placeholder),
wired to your tools (code exec, emotion analyzer, notification, search).
This file is safe to run locally for testing with a MOCK LLM or with a real Gemini API key.
"""

import os
import json
from typing import Dict, Any, List, Optional

# Import ADK components
from google.adk.agents import LlmAgent
from google.adk.models.google_llm import Gemini
from google.genai import types

# Configure Model Retry on errors
retry_config = types.HttpRetryOptions(
    attempts=5,
    exp_base=7,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504],
)

# Demo asset (your uploaded file)
SAMPLE_IMAGE_URL = "/mnt/data/83a2f29c-dad2-453d-b799-ef9c7a86d88a.png"

# -----------------------
# Lightweight tool wrappers (use your real tool implementations)
# -----------------------
class CodeExecTool:
    def compute_habit_metrics(self, logs: List[Dict[str,Any]]):
        # Replace with your analytics code (pandas etc.)
        return {"adherence": 0.8, "trend": "improving"}

class EmotionPatternAnalyzer:
    def analyze(self, entries: List[str]):
        # Replace with your emotion analysis; this is a mock
        return {"emotion": "mixed", "patterns": []}

class MockNotificationTool:
    def send(self, user_id: str, message: str):
        # For production, swap with an OpenAPI tool that calls your messaging service
        print(f"[NOTIFY] -> {user_id}: {message}")
        return {"success": True, "message": f"Notification sent to {user_id}"}

class GoogleSearchTool:
    def search(self, query: str):
        return [{"title": "Example", "url": "https://example.com"}]

# -----------------------
# Tool functions for ADK
# -----------------------
def compute_habit_metrics(logs: List[Dict[str,Any]]) -> Dict[str, Any]:
    """Compute habit tracking metrics from logs."""
    tool = CodeExecTool()
    return tool.compute_habit_metrics(logs)

def analyze_emotions(entries: List[str]) -> Dict[str, Any]:
    """Analyze emotional patterns from text entries."""
    tool = EmotionPatternAnalyzer()
    return tool.analyze(entries)

def send_notification(user_id: str, message: str) -> Dict[str, Any]:
    """Send a notification to a user."""
    tool = MockNotificationTool()
    return tool.send(user_id, message)

def search_web(query: str) -> Dict[str, Any]:
    """Search the web for information."""
    tool = GoogleSearchTool()
    results = tool.search(query)
    return {"results": results, "query": query}

# Get API key from environment
google_api_key = os.getenv("GOOGLE_API_KEY")

# Create the ADK agent
root_agent = LlmAgent(
    model=Gemini(
        model="gemini-2.0-flash-exp",
        api_key=google_api_key,
        retry_options=retry_config
    ),
    name="sample_agent",
    description="A helpful life coach agent that assists with goals, habits, and personal development.",
    instruction="""You are a helpful, empathetic life coach. Assist users with:
- Setting and tracking goals
- Building and maintaining habits
- Emotional reflection and well-being
- Personal development and growth
- Providing encouragement and support

Be warm, supportive, and provide actionable advice. Use the available tools to help users track their progress.""",
    tools=[
        compute_habit_metrics,
        analyze_emotions,
        send_notification,
        search_web
    ]
)

# -----------------------
# If run as a script, expose a small test server + CLI demo
# -----------------------
if __name__ == "__main__":
    import argparse, pprint
    parser = argparse.ArgumentParser()
    parser.add_argument("--test", action="store_true", help="Run a quick local test")
    args = parser.parse_args()

    if args.test:
        print("=== Quick test: tools ===")
        print("Habit metrics:", compute_habit_metrics([]))
        print("Emotion analysis:", analyze_emotions(["I feel great today"]))
        print("Notification:", send_notification("test_user", "Test message"))
        print("Web search:", search_web("life coaching tips"))
