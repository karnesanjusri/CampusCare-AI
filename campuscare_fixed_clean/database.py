# ═══════════════════════════════════════════════════════════════════════════════
# CampusCare AI — database.py
# All SQLite database operations: users, sessions, messages, social, emotions
# ═══════════════════════════════════════════════════════════════════════════════

import sqlite3
import hashlib
import json
import re
from config import DB_FILE


def get_db():
    conn = sqlite3.connect(DB_FILE, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            email TEXT DEFAULT '',
            fb_connected INTEGER DEFAULT 0,
            ig_connected INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS sessions(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT DEFAULT 'New Chat',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS messages(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            emotion TEXT DEFAULT '',
            voice_tone TEXT DEFAULT '',
            voice_transcript TEXT DEFAULT '',
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS social(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            platform TEXT NOT NULL,
            friends TEXT DEFAULT '[]',
            UNIQUE(user_id, platform)
        );
        CREATE TABLE IF NOT EXISTS emotion_log(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            emotion TEXT,
            source TEXT DEFAULT 'text',
            ts TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS assessments(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            type TEXT NOT NULL,
            score INTEGER NOT NULL,
            interpretation TEXT NOT NULL,
            answers TEXT NOT NULL,
            ts TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """)


# ─── AUTH ─────────────────────────────────────────────────────────────────────
def _hash(pw):
    return hashlib.sha256(("cc_v1_" + pw).encode()).hexdigest()


def register_user(username, password, email=""):
    try:
        with get_db() as c:
            c.execute(
                "INSERT INTO users(username,password_hash,email) VALUES(?,?,?)",
                (username.strip(), _hash(password), email)
            )
        return True, "Account created! Welcome to CampusCare AI 🎓"
    except sqlite3.IntegrityError:
        return False, "Username already taken. Try another."


def login_user(username, password):
    with get_db() as c:
        row = c.execute(
            "SELECT * FROM users WHERE username=? AND password_hash=?",
            (username.strip(), _hash(password))
        ).fetchone()
    return (True, dict(row)) if row else (False, None)


def reload_user(uid):
    with get_db() as c:
        row = c.execute("SELECT * FROM users WHERE id=?", (uid,)).fetchone()
    return dict(row) if row else None


# ─── SESSIONS ─────────────────────────────────────────────────────────────────
def get_sessions(uid):
    with get_db() as c:
        rows = c.execute(
            "SELECT * FROM sessions WHERE user_id=? ORDER BY updated_at DESC LIMIT 20",
            (uid,)
        ).fetchall()
    return [dict(r) for r in rows]


def new_session(uid, title):
    with get_db() as c:
        cur = c.execute(
            "INSERT INTO sessions(user_id,title) VALUES(?,?)", (uid, title)
        )
    return cur.lastrowid


def set_session_title(sid, title):
    with get_db() as c:
        c.execute("UPDATE sessions SET title=? WHERE id=?", (title[:40], sid))


# ─── MESSAGES ─────────────────────────────────────────────────────────────────
def save_message(sid, uid, role, content, emotion="", voice_tone="", voice_transcript=""):
    content = re.sub(r'<[^>]+>', '', content)
    with get_db() as c:
        c.execute(
            "INSERT INTO messages(session_id,user_id,role,content,emotion,voice_tone,voice_transcript) "
            "VALUES(?,?,?,?,?,?,?)",
            (sid, uid, role, content, emotion, voice_tone, voice_transcript)
        )
        c.execute("UPDATE sessions SET updated_at=CURRENT_TIMESTAMP WHERE id=?", (sid,))


def get_messages(sid):
    with get_db() as c:
        rows = c.execute(
            "SELECT * FROM messages WHERE session_id=? ORDER BY timestamp", (sid,)
        ).fetchall()
    return [dict(r) for r in rows]


# ─── SOCIAL ───────────────────────────────────────────────────────────────────
def connect_social(uid, platform, friends):
    with get_db() as c:
        c.execute(
            "INSERT INTO social(user_id,platform,friends) VALUES(?,?,?) "
            "ON CONFLICT(user_id,platform) DO UPDATE SET friends=excluded.friends",
            (uid, platform, json.dumps(friends))
        )
        field = "fb_connected" if platform == "facebook" else "ig_connected"
        c.execute(f"UPDATE users SET {field}=1 WHERE id=?", (uid,))


def get_social(uid):
    with get_db() as c:
        rows = c.execute("SELECT * FROM social WHERE user_id=?", (uid,)).fetchall()
    result = []
    for r in rows:
        d = dict(r)
        d["friends"] = json.loads(d["friends"] or "[]")
        result.append(d)
    return result


# ─── EMOTION LOG ──────────────────────────────────────────────────────────────
def log_emotion(uid, emotion, source="text"):
    with get_db() as c:
        c.execute(
            "INSERT INTO emotion_log(user_id,emotion,source) VALUES(?,?,?)",
            (uid, emotion.lower(), source)
        )


def get_emotion_history(uid, n=5):
    with get_db() as c:
        rows = c.execute(
            "SELECT * FROM emotion_log WHERE user_id=? ORDER BY ts DESC LIMIT ?",
            (uid, n)
        ).fetchall()
    return [dict(r) for r in rows]


# ─── ASSESSMENTS ──────────────────────────────────────────────────────────────
def save_assessment(uid, atype, score, interp, answers):
    with get_db() as c:
        c.execute(
            "INSERT INTO assessments(user_id,type,score,interpretation,answers) VALUES(?,?,?,?,?)",
            (uid, atype, score, interp, json.dumps(answers))
        )

def get_assessments(uid):
    with get_db() as c:
        rows = c.execute(
            "SELECT * FROM assessments WHERE user_id=? ORDER BY ts DESC",
            (uid,)
        ).fetchall()
    result = []
    for r in rows:
        d = dict(r)
        d["answers"] = json.loads(d["answers"] or "{}")
        result.append(d)
    return result


# Initialize on import
init_db()
