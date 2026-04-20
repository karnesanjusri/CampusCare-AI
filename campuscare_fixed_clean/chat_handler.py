# ═══════════════════════════════════════════════════════════════════════════════
# CampusCare AI — chat_handler.py
# Core message sending logic: builds prompt, calls AI, saves messages
# ═══════════════════════════════════════════════════════════════════════════════

import streamlit as st

from ai_engine import ai_call, build_system_prompt, clean_text
from database import (save_message, get_messages, new_session, set_session_title,
                      log_emotion, get_emotion_history, get_assessments)



def do_send(text: str, is_voice: bool = False, face_emotion: str = None, photo_bytes: bytes = None):
    """Process and send a user message, generating an AI counselor response."""
    if not text.strip():
        return

    user = st.session_state.user
    un   = user["username"]

    # Create session if needed
    if not st.session_state.sid:
        sid = new_session(user["id"], text[:35])
        st.session_state.sid = sid
    sid = st.session_state.sid

    # Save and append user message
    save_message(sid, user["id"], "user", text)

    st.session_state.messages.append({
        "role": "user", "content": text, "timestamp": "",
        "social_card": "", "suggestion_posts": "",
        "is_voice": is_voice,
        "photo_bytes": photo_bytes,
    })

    # Build system prompt
    em_hist    = get_emotion_history(user["id"], 4)
    latest_as  = get_assessments(user["id"])
    as_data    = latest_as[0] if latest_as else None
    sys_prompt = build_system_prompt(un, [], face_emotion, None, em_hist, as_data)

    # Personalization hint based on conversation length
    extra = ""
    msg_count = len(st.session_state.messages)
    if msg_count > 4:
        extra += f"\n\nThis student has been talking with you for {msg_count} messages. Be MORE personal, reference earlier things they said, call them {un} occasionally."

    full_sys = sys_prompt + extra
    new_hist = st.session_state.conv_hist + [{"role": "user", "content": text}]

    # Call the AI counselor
    ai_text = ai_call(new_hist, system=full_sys, temp=0.78, tokens=380)
    ai_text = clean_text(ai_text)

    # Extract emotion
    active_emotion = _detect_text_emotion(text)

    # Log emotion for journey tracking
    if active_emotion != "neutral":
        log_emotion(user["id"], active_emotion, "text")

    audio_b64 = ""
    if is_voice:
        try:
            from voice_engine import generate_speech
            audio_b64 = generate_speech(ai_text)
        except Exception:
            pass

    # Save AI response
    save_message(sid, user["id"], "ai", ai_text)
    st.session_state.conv_hist = new_hist + [{"role": "assistant", "content": ai_text}]

    # Auto-title session on first exchange
    all_msgs = get_messages(sid)
    if len(all_msgs) <= 2:
        set_session_title(sid, text[:35])

    st.session_state.messages.append({
        "role": "ai", "content": ai_text, "timestamp": "",
        "social_card": "",
        "suggestion_posts": "",
        "audio_b64": audio_b64,
        "is_voice": is_voice,
    })
    st.rerun()


def _detect_text_emotion(text: str) -> str:
    """Simple keyword-based text emotion detection as fallback."""
    text = text.lower()
    if any(w in text for w in ["stress", "overwhelm", "pressure", "can't cope", "too much"]):
        return "stressed"
    if any(w in text for w in ["anxious", "worry", "panic", "nervous", "scared"]):
        return "anxious"
    if any(w in text for w in ["sad", "depress", "cry", "unhappy", "upset", "miserable"]):
        return "sad"
    if any(w in text for w in ["alone", "lonely", "isolated", "nobody", "no one"]):
        return "lonely"
    if any(w in text for w in ["angry", "furious", "mad", "irritated", "annoyed"]):
        return "angry"
    if any(w in text for w in ["tired", "exhausted", "sleep", "fatigue", "drained"]):
        return "tired"
    if any(w in text for w in ["happy", "great", "excited", "wonderful", "amazing"]):
        return "happy"
    if any(w in text for w in ["afraid", "fear", "terrified", "phobia"]):
        return "fearful"
    return "neutral"
