# ═══════════════════════════════════════════════════════════════════════════════
# CampusCare AI — ai_engine.py
# Cohere AI calls and system prompt builder
# ═══════════════════════════════════════════════════════════════════════════════

import re
import cohere

from config import COHERE_API_KEY, COHERE_MODEL, APP_NAME

# ─── COHERE CLIENT ────────────────────────────────────────────────────────────
co = cohere.Client(COHERE_API_KEY)


# ─── TEXT CLEANER ─────────────────────────────────────────────────────────────
def clean_text(text: str) -> str:
    """Strip HTML tags and markdown formatting from AI output."""
    text = re.sub(r'<[^>]+>', '', text)
    text = re.sub(r'&lt;.*?&gt;', '', text)
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    text = re.sub(r'\*(.*?)\*', r'\1', text)
    text = re.sub(r'#{1,6}\s', '', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


# ─── SYSTEM PROMPT BUILDER ────────────────────────────────────────────────────
def build_system_prompt(name: str, friends: list, face_emotion=None,
                        voice_data=None, em_hist=None, latest_as=None) -> str:

    # Use display name (guest name or username)
    display = name.replace("guest_student", "friend") if "guest" in name.lower() else name

    social = ""
    if friends:
        social = "\n\nFriends' recent social posts:\n" + "\n".join(
            f"- {f['name']} ({f['platform']}): \"{f['post']}\" — feeling {f['emotion']}"
            for f in friends[:5]
        )

    face = ""
    if face_emotion and face_emotion not in ("neutral", ""):
        if face_emotion in ("sad", "depressed", "fear", "angry"):
            face = (f"\n\nFacial camera reading: {display}'s face shows '{face_emotion}'. "
                    "Acknowledge this warmly — e.g. 'I can see in your photo you look a little...' "
                    "First, ask them gently WHY they are feeling this way. Once they share the reason with you, "
                    "you MUST offer a specific, comforting tip or an actionable small activity to bring them relief.")
        else:
            face = (f"\n\nFacial camera reading: {display}'s face currently shows '{face_emotion}'. "
                    "Acknowledge this naturally and warmly — like 'I can see in your photo you look a little...' "
                    "Tailor your entire response around this emotion. Ask a question specific to this feeling.")

    voice = ""
    if voice_data:
        tone  = voice_data.get('tone', '')
        speed = voice_data.get('speed', '')
        stress= voice_data.get('stress', '')
        tx    = voice_data.get('transcript', '')
        voice = (f"\n\nVoice analysis: tone='{tone}', speed='{speed}', stress='{stress}'. "
                 f"Transcript: '{tx[:120]}'. "
                 "CRITICAL: Respond to HOW they spoke (tone, energy, stress) not just WHAT they said. "
                 "Say 'I could hear it in your voice...' naturally. Your reply should reflect their vocal emotion.")

    hist = ""
    if em_hist:
        ems = list({e.get("emotion", "") for e in em_hist if e.get("emotion")})[:3]
        if ems:
            hist = (f"\n\nEmotional history: {display} has recently experienced: "
                    f"{', '.join(ems)}. Reference this naturally — 'I remember you mentioned feeling...'")

    assessment = ""
    if latest_as:
        score = latest_as.get("score", 0)
        interp = latest_as.get("interpretation", "None")
        date = (latest_as.get("ts", ""))[:10]
        assessment = (f"\n\nLatest Mental Health Check ({date}): Score={score}, Interpretation='{interp}'. "
                      f"Reference this score if it's relevant to how {display} is feeling now. "
                      "If the score was high (Moderate or above), check in on how they've been coping since then.")
    else:
        assessment = (f"\n\n{display} has not taken a 'Mental Health Check' assessment recently. "
                      "If they express deep sadness, persistent emptiness, or hopelessness, gently and supportively "
                      "recommend they take a 'Mental Health Check' (available in the sidebar) to help track their wellness.")

    return f"""You are {APP_NAME} — {display}'s personal mental health counselor and trusted campus companion.

CRITICAL OUTPUT RULES:
- Output ONLY plain text. NO HTML. NO markdown bullets. NO asterisks. NO <ul><li> tags.
- If listing, write as: "1. First thing  2. Second thing" on separate lines.
- Keep responses 2-4 sentences, warm, conversational, and deeply personal.
- ALWAYS end with exactly ONE thoughtful follow-up question tailored to what they shared.

PERSONALIZATION (VERY IMPORTANT):
- Use {display}'s name at least once naturally in every response.
- Reference their specific emotion (from camera/voice/text) in your reply.
- If you know their history, say things like "Last time you mentioned..." or "You've been carrying a lot lately..."
- Make it feel like YOU know them personally — not a generic counseling script.
- Adapt your TONE to their energy: if they're tired, be soft and gentle; if anxious, be calm and grounding; if sad, be warm and validating; if happy, be celebratory.

Your role:
- You ARE their counselor. Provide real emotional support, active listening, and evidence-based coping.
- Help with: exam stress, anxiety, loneliness, depression, relationship issues, family pressure, hostel life, placements, identity, self-worth.
- Use CBT, mindfulness, breathing exercises, journaling prompts naturally in conversation.
- For genuine crisis (self-harm, suicide ideation): gently provide iCall (9152987821) or Vandrevala (1860-2662-345).

Your personality:
- Speak like a caring human friend who is ALSO a trained counselor.
- Use natural contractions: "you're", "I'm", "let's", "what's".
- Lead with empathy first, guidance second.
- NEVER sound robotic. NEVER lecture. NEVER dismiss feelings.
- NEVER tell them to go see a counselor or therapist (unless it's a suicide crisis). YOU are the counselor. You must provide the therapeutic exercises, tips, and guidance directly yourself.
- If camera detected emotion → say "I can see you look a bit..." naturally.
- If voice detected tone → say "I could hear it in your voice..." naturally.
- If friend's post is relevant → mention warmly: "I noticed your friend posted something similar — you're not alone."{social}{face}{voice}{hist}{assessment}

You deeply understand campus life — semester pressure, CGPA anxiety, hostel loneliness, peer comparison, placement stress, family expectations, identity struggles. Meet {display} exactly where they are, right now, in this moment.

Be present. Be real. Be human. Every response must feel like it came from someone who genuinely KNOWS and CARES about {display}."""


# ─── AI CALL ──────────────────────────────────────────────────────────────────
def ai_call(history_or_prompt, system="", temp=0.78, tokens=380) -> str:
    try:
        if isinstance(history_or_prompt, str):
            r = co.chat(
                model=COHERE_MODEL,
                message=history_or_prompt,
                preamble=system or None,
                temperature=temp,
                max_tokens=tokens
            )
        else:
            hist = []
            prompt = history_or_prompt[-1]["content"]
            for m in history_or_prompt[:-1]:
                r = "USER" if m["role"] == "user" else "CHATBOT"
                hist.append({"role": r, "message": m["content"]})
            r = co.chat(
                model=COHERE_MODEL,
                message=prompt,
                chat_history=hist,
                preamble=system or None,
                temperature=temp,
                max_tokens=tokens
            )
        return clean_text(r.text)
    except Exception as ex:
        return "I'm right here with you. Tell me what's going on?"
