"""
Handles per-user identity and conversation history.
Currently in-memory (resets on restart) — will be swapped for
Postgres/SQLAlchemy later without changing the handler code that uses it.
"""

# user_id -> { "username": ..., "full_name": ..., "history": [...] }
user_sessions = {}

MAX_HISTORY = 20  # number of messages kept per user, trimmed to control token usage


def get_or_create_session(user_id: int, username: str = None, full_name: str = None) -> dict:
    """Fetch existing session for a user, or create a new one if first time seeing them."""
    if user_id not in user_sessions:
        user_sessions[user_id] = {
            "user_id": user_id,
            "username": username,
            "full_name": full_name,
            "history": [],
        }
    else:
        # keep stored username/full_name fresh in case they changed it
        if username:
            user_sessions[user_id]["username"] = username
        if full_name:
            user_sessions[user_id]["full_name"] = full_name

    return user_sessions[user_id]


def add_message(user_id: int, role: str, content: str) -> None:
    """Append a message to a user's history and trim to MAX_HISTORY."""
    if user_id not in user_sessions:
        get_or_create_session(user_id)

    user_sessions[user_id]["history"].append({"role": role, "content": content})
    user_sessions[user_id]["history"] = user_sessions[user_id]["history"][-MAX_HISTORY:]


def get_history(user_id: int) -> list:
    """Return the conversation history for a user (empty list if none yet)."""
    return user_sessions.get(user_id, {}).get("history", [])


def clear_history(user_id: int) -> None:
    """Reset a user's conversation history (e.g. for a /reset command later)."""
    if user_id in user_sessions:
        user_sessions[user_id]["history"] = []


def get_all_sessions() -> dict:
    """Useful for debugging/admin commands."""
    return user_sessions