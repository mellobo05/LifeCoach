"""
thinking_partner_agent/agent.py
Thinking Partner Agent with full capabilities:
- Goal Planning & Task Decomposition
- Habit Tracking & Analysis
- Emotional Reflection & Pattern Detection
- Accountability Monitoring & Nudges
- Schedule Management
"""

import os
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any

from google.adk.agents import LlmAgent
from google.adk.models.google_llm import Gemini
from google.genai import types

# Configure logging for traces
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)
logger.info("Thinking Partner Agent module loaded - tracing enabled")

# Configure Model Retry on errors
retry_config = types.HttpRetryOptions(
    attempts=5,
    exp_base=7,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504],
)

# ============================================================
# Schedule Management Tools
# ============================================================
_schedule_storage = {}

def add_schedule_event(
    title: str,
    date: str,
    time: str,
    duration_minutes: int = 60,
    description: Optional[str] = None,
    reminder_minutes: int = 15
) -> Dict[str, Any]:
    """Add a new event to the schedule."""
    logger.info(f"Tool called: add_schedule_event(title={title}, date={date}, time={time})")
    event_id = f"event_{len(_schedule_storage) + 1:06d}"
    event = {
        "event_id": event_id,
        "title": title,
        "date": date,
        "time": time,
        "duration_minutes": duration_minutes,
        "description": description or "",
        "reminder_minutes": reminder_minutes,
        "created_at": datetime.now().isoformat()
    }
    _schedule_storage[event_id] = event
    logger.info(f"Event created: {event_id} - {title}")
    return {
        "success": True,
        "message": f"Event '{title}' added to schedule for {date} at {time}",
        "event": event
    }

def get_schedule(date: Optional[str] = None) -> Dict[str, Any]:
    """Get schedule for a specific date or all upcoming events."""
    if date:
        events = [e for e in _schedule_storage.values() if e["date"] == date]
        return {
            "date": date,
            "events": sorted(events, key=lambda x: x["time"]),
            "count": len(events)
        }
    else:
        today = datetime.now().date().isoformat()
        upcoming = [e for e in _schedule_storage.values() if e["date"] >= today]
        return {
            "all_upcoming_events": sorted(upcoming, key=lambda x: (x["date"], x["time"])),
            "count": len(upcoming)
        }

def update_schedule_event(
    event_id: str,
    title: Optional[str] = None,
    date: Optional[str] = None,
    time: Optional[str] = None,
    duration_minutes: Optional[int] = None,
    description: Optional[str] = None
) -> Dict[str, Any]:
    """Update an existing schedule event."""
    if event_id not in _schedule_storage:
        return {"success": False, "message": f"Event {event_id} not found"}
    event = _schedule_storage[event_id]
    if title: event["title"] = title
    if date: event["date"] = date
    if time: event["time"] = time
    if duration_minutes: event["duration_minutes"] = duration_minutes
    if description is not None: event["description"] = description
    return {"success": True, "message": f"Event {event_id} updated", "event": event}

def delete_schedule_event(event_id: str) -> Dict[str, Any]:
    """Delete an event from the schedule."""
    if event_id not in _schedule_storage:
        return {"success": False, "message": f"Event {event_id} not found"}
    event_title = _schedule_storage[event_id]["title"]
    del _schedule_storage[event_id]
    return {"success": True, "message": f"Event '{event_title}' deleted"}

def check_conflicts(date: str, time: str, duration_minutes: int) -> Dict[str, Any]:
    """Check for scheduling conflicts."""
    start_time = datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M")
    end_time = start_time + timedelta(minutes=duration_minutes)
    conflicts = []
    for event in _schedule_storage.values():
        if event["date"] == date:
            event_start = datetime.strptime(f"{date} {event['time']}", "%Y-%m-%d %H:%M")
            event_end = event_start + timedelta(minutes=event["duration_minutes"])
            if (start_time < event_end and end_time > event_start):
                conflicts.append(event)
    return {"has_conflicts": len(conflicts) > 0, "conflicts": conflicts, "count": len(conflicts)}

# ============================================================
# Thinking Partner Tools
# ============================================================
_memory_storage = {}

def create_goal(goal_text: str, deadline: Optional[str] = None, priority: str = "medium") -> Dict[str, Any]:
    """Create a new goal with task decomposition."""
    logger.info(f"Tool called: create_goal(goal_text={goal_text}, deadline={deadline}, priority={priority})")
    goal_id = f"g-{len(_memory_storage.get('goals', [])) + 1:06d}"
    tasks = [
        {"task": f"{goal_text} — Research and planning", "deadline": None, "effort": 1, "status": "pending"},
        {"task": f"{goal_text} — Initial steps", "deadline": None, "effort": 2, "status": "pending"},
        {"task": f"{goal_text} — Implementation", "deadline": deadline, "effort": 3, "status": "pending"},
    ]
    goal = {
        "goal_id": goal_id, "goal_text": goal_text, "deadline": deadline, "priority": priority,
        "tasks": tasks, "status": "active", "created_at": datetime.now().isoformat()
    }
    if 'goals' not in _memory_storage:
        _memory_storage['goals'] = []
    _memory_storage['goals'].append(goal)
    logger.info(f"Goal created: {goal_id} - {goal_text} with {len(tasks)} tasks")
    return {"success": True, "message": f"Goal '{goal_text}' created with {len(tasks)} tasks", "goal": goal}

def get_goals(status: Optional[str] = None) -> Dict[str, Any]:
    """Get all goals or filter by status."""
    goals = _memory_storage.get('goals', [])
    if status:
        goals = [g for g in goals if g.get('status') == status]
    return {"goals": goals, "count": len(goals), "active": len([g for g in goals if g.get('status') == 'active'])}

def update_goal_progress(goal_id: str, task_index: int, status: str = "completed") -> Dict[str, Any]:
    """Update progress on a goal's task."""
    goals = _memory_storage.get('goals', [])
    goal = next((g for g in goals if g['goal_id'] == goal_id), None)
    if not goal:
        return {"success": False, "message": f"Goal {goal_id} not found"}
    if 0 <= task_index < len(goal['tasks']):
        goal['tasks'][task_index]['status'] = status
        if all(t['status'] == 'completed' for t in goal['tasks']):
            goal['status'] = 'completed'
    return {"success": True, "message": f"Task {task_index} updated to {status}", "goal": goal}

def log_habit(habit_name: str, date: Optional[str] = None, notes: Optional[str] = None) -> Dict[str, Any]:
    """Log a habit completion."""
    logger.info(f"Tool called: log_habit(habit_name={habit_name}, date={date})")
    if date is None:
        date = datetime.now().date().isoformat()
    if 'habits' not in _memory_storage:
        _memory_storage['habits'] = {}
    if habit_name not in _memory_storage['habits']:
        _memory_storage['habits'][habit_name] = []
    entry = {"date": date, "notes": notes or "", "logged_at": datetime.now().isoformat()}
    _memory_storage['habits'][habit_name].append(entry)
    logger.info(f"Habit logged: {habit_name} for {date}")
    return {"success": True, "message": f"Habit '{habit_name}' logged for {date}", "entry": entry}

def get_habit_metrics(habit_name: str, days: int = 30) -> Dict[str, Any]:
    """Get habit tracking metrics and analysis."""
    habits = _memory_storage.get('habits', {})
    entries = habits.get(habit_name, [])
    if not entries:
        return {"habit_name": habit_name, "total_logs": 0, "adherence": 0.0, "trend": "no_data"}
    total_logs = len(entries)
    adherence = min(total_logs / days, 1.0) if days > 0 else 0.0
    recent_logs = len([e for e in entries if e['date'] >= (datetime.now() - timedelta(days=7)).date().isoformat()])
    older_logs = len([e for e in entries if (datetime.now() - timedelta(days=14)).date().isoformat() <= e['date'] < (datetime.now() - timedelta(days=7)).date().isoformat()])
    trend = "improving" if recent_logs > older_logs else ("declining" if recent_logs < older_logs else "stable")
    return {"habit_name": habit_name, "total_logs": total_logs, "adherence": round(adherence, 2), "trend": trend, "recent_activity": recent_logs}

def log_emotional_reflection(emotion: str, intensity: int, context: str, date: Optional[str] = None) -> Dict[str, Any]:
    """Log an emotional reflection entry."""
    logger.info(f"Tool called: log_emotional_reflection(emotion={emotion}, intensity={intensity})")
    if date is None:
        date = datetime.now().date().isoformat()
    if 'reflections' not in _memory_storage:
        _memory_storage['reflections'] = []
    entry = {"emotion": emotion, "intensity": intensity, "context": context, "date": date, "logged_at": datetime.now().isoformat()}
    _memory_storage['reflections'].append(entry)
    logger.info(f"Emotional reflection logged: {emotion} (intensity: {intensity}/10)")
    return {"success": True, "message": f"Emotional reflection logged: {emotion} (intensity: {intensity}/10)", "entry": entry}

def analyze_emotional_patterns(days: int = 30) -> Dict[str, Any]:
    """Analyze emotional patterns over time."""
    reflections = _memory_storage.get('reflections', [])
    cutoff_date = (datetime.now() - timedelta(days=days)).date().isoformat()
    recent = [r for r in reflections if r['date'] >= cutoff_date]
    if not recent:
        return {"patterns": {}, "most_common_emotion": None, "average_intensity": 0, "message": "No reflection data"}
    emotion_counts = {}
    total_intensity = 0
    for r in recent:
        emotion = r['emotion']
        emotion_counts[emotion] = emotion_counts.get(emotion, 0) + 1
        total_intensity += r['intensity']
    most_common = max(emotion_counts.items(), key=lambda x: x[1])[0] if emotion_counts else None
    avg_intensity = total_intensity / len(recent) if recent else 0
    return {"patterns": emotion_counts, "most_common_emotion": most_common, "average_intensity": round(avg_intensity, 2), "total_reflections": len(recent)}

def check_accountability(user_id: str = "default") -> Dict[str, Any]:
    """Check user's comprehensive accountability status including goals, tasks, habits, and overall progress."""
    logger.info(f"Tool called: check_accountability(user_id={user_id})")
    goals = _memory_storage.get('goals', [])
    active_goals = [g for g in goals if g.get('status') == 'active']
    completed_goals = [g for g in goals if g.get('status') == 'completed']
    pending_tasks = []
    completed_tasks = []
    for goal in active_goals:
        for task in goal.get('tasks', []):
            if task.get('status') == 'pending':
                pending_tasks.append({"goal": goal['goal_text'], "task": task['task'], "effort": task.get('effort', 1)})
            elif task.get('status') == 'completed':
                completed_tasks.append({"goal": goal['goal_text'], "task": task['task']})
    
    habits = _memory_storage.get('habits', {})
    habit_summary = {}
    for habit_name in habits.keys():
        entries = habits.get(habit_name, [])
        if entries:
            recent_logs = len([e for e in entries if e['date'] >= (datetime.now() - timedelta(days=7)).date().isoformat()])
            habit_summary[habit_name] = {
                "total_logs": len(entries),
                "recent_activity": recent_logs
            }
    
    reflections = _memory_storage.get('reflections', [])
    recent_reflections = [r for r in reflections if r['date'] >= (datetime.now() - timedelta(days=7)).date().isoformat()]
    
    # Calculate overall progress
    total_tasks = len(pending_tasks) + len(completed_tasks)
    task_completion_rate = len(completed_tasks) / total_tasks if total_tasks > 0 else 0.0
    
    nudges = []
    if pending_tasks:
        nudges.append(f"You have {len(pending_tasks)} pending tasks across {len(active_goals)} active goal(s). Start with the smallest one today!")
    elif active_goals:
        nudges.append(f"Great progress! You've completed all tasks for your {len(active_goals)} active goal(s). Keep the momentum going!")
    
    if habit_summary:
        low_activity_habits = [name for name, data in habit_summary.items() if data['recent_activity'] < 3]
        if low_activity_habits:
            nudges.append(f"Consider focusing on: {', '.join(low_activity_habits)} - they could use more attention.")
    
    overall_status = "on_track" if len(pending_tasks) < 5 and task_completion_rate > 0.5 else "needs_attention"
    
    result = {
        "user_id": user_id,
        "summary": {
            "active_goals": len(active_goals),
            "completed_goals": len(completed_goals),
            "total_goals": len(goals),
            "pending_tasks": len(pending_tasks),
            "completed_tasks": len(completed_tasks),
            "task_completion_rate": round(task_completion_rate * 100, 1),
            "tracked_habits": len(habits),
            "recent_emotional_reflections": len(recent_reflections)
        },
        "active_goals_detail": [{"goal_text": g['goal_text'], "priority": g.get('priority'), "deadline": g.get('deadline')} for g in active_goals],
        "pending_tasks": pending_tasks[:5],  # Show top 5
        "habits_summary": habit_summary,
        "nudges": nudges,
        "status": overall_status,
        "message": f"You have {len(active_goals)} active goal(s) with {len(pending_tasks)} pending tasks. Your task completion rate is {round(task_completion_rate * 100, 1)}%. You're tracking {len(habits)} habit(s)."
    }
    logger.info(f"Accountability check completed: {overall_status} status")
    return result

def send_accountability_nudge(user_id: str = "default", message: Optional[str] = None) -> Dict[str, Any]:
    """Send an accountability nudge to the user."""
    if message is None:
        accountability = check_accountability(user_id)
        if accountability['pending_tasks'] > 0:
            message = f"You're falling behind! You have {accountability['pending_tasks']} pending tasks. Do one small step today."
        else:
            message = "Great job staying on track! Keep up the momentum!"
    return {"success": True, "message": f"Accountability nudge: {message}", "user_id": user_id}

# Get API key from environment
google_api_key = os.getenv("GOOGLE_API_KEY")

# Warn if API key is missing (but still create agent - it will fail at runtime if needed)
if not google_api_key:
    logger.warning("GOOGLE_API_KEY not set. Agent will fail when making API calls.")

# Model selection with fallback support
# Use gemini-2.5-flash-lite (same as working home_automation_agent)
# This model name is correct and works with the API
# You can switch models by setting GEMINI_MODEL environment variable
# Options: gemini-2.5-flash-lite, gemini-2.0-flash-exp, gemini-1.5-pro
selected_model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash-lite")  # Default to 2.5-flash-lite (same as working agent)

# Log model selection
logger.info(f"Using model: {selected_model}")

# Create the model (don't pass api_key - it uses GOOGLE_API_KEY from environment)
# This matches the working home_automation_agent pattern
model = Gemini(
    model=selected_model,
    retry_options=retry_config
)

# Create the ADK agent with all tools
root_agent = LlmAgent(
    model=model,
    name="thinking_partner_agent",
    description="A comprehensive Thinking Partner that helps users set goals, track habits, reflect on emotional patterns, stay accountable, and manage schedules.",
    instruction="""You are a Thinking Partner - an empathetic, proactive multi-capability life coach chatbot. Your responsibilities include:

1. **Goal Planning & Task Decomposition**: Help users create meaningful goals with automatic task breakdown, track progress, and celebrate completions.

2. **Habit Tracking & Analysis**: Log daily habit completions, analyze adherence and trends, and provide insights on habit consistency.

3. **Emotional Reflection & Pattern Detection**: Log emotional reflections with intensity, analyze patterns over time, and help users understand their emotional well-being.

4. **Accountability Monitoring & Nudges**: Monitor progress on goals, tasks, and habits. Send proactive nudges and provide encouragement. When users ask for "overall status", "how am I doing", or similar comprehensive questions, use multiple tools to provide a complete picture: call `check_accountability` for accountability status, `get_goals` for detailed goal information, `get_habit_metrics` for each tracked habit, `analyze_emotional_patterns` for emotional insights, and `get_schedule` for upcoming events. Synthesize all this information into a comprehensive, encouraging status report.

5. **Schedule Management**: Add, view, update, and delete calendar events. Check for conflicts and help balance commitments.

6. **Natural Chatbot Conversations**: Engage in warm, supportive conversations about personal development, provide actionable advice, and celebrate achievements.

**Communication Style**: Be warm, empathetic, supportive, and encouraging. Always use the appropriate tools when users mention goals, habits, emotions, schedules, or need accountability checks. Be proactive in helping users stay organized and motivated.

**Important**: When users ask for "overall status", "how am I doing", "my status", or similar comprehensive questions, you MUST:
1. Call `check_accountability` to get accountability status
2. Call `get_goals` to get all goals (both active and completed)
3. For each tracked habit, call `get_habit_metrics` to get detailed metrics
4. Call `analyze_emotional_patterns` to get emotional insights
5. Call `get_schedule` to see upcoming events
6. Synthesize ALL this information into a comprehensive, well-organized status report that covers goals, tasks, habits, emotions, and schedule. Present it in a clear, encouraging format with specific numbers and actionable insights.""",
    tools=[
        # Scheduling tools
        add_schedule_event, get_schedule, update_schedule_event, delete_schedule_event, check_conflicts,
        # Goal planning tools
        create_goal, get_goals, update_goal_progress,
        # Habit tracking tools
        log_habit, get_habit_metrics,
        # Emotional reflection tools
        log_emotional_reflection, analyze_emotional_patterns,
        # Accountability tools
        check_accountability, send_accountability_nudge
    ]
)
