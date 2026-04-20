# ═══════════════════════════════════════════════════════════════════════════════
# CampusCare AI — pages.py
# Auth page + main chat page
# ═══════════════════════════════════════════════════════════════════════════════

import streamlit as st

from config import (APP_NAME, APP_ICON, APP_TAGLINE, APP_SUBTITLE,
                    ECLASS, EICON, EMOTION_Q)
from database import (register_user, login_user,
                      get_sessions, get_messages,
                      get_emotion_history, save_message, new_session,
                      save_assessment, get_assessments)
from chat_handler import do_send
from ai_engine import clean_text
from assessment_engine import PHQ9_QUESTIONS, PHQ9_OPTIONS, calculate_phq9


# ─── AUTH PAGE ────────────────────────────────────────────────────────────────
def page_auth():
    st.markdown(f"""
    <div class="navbar">
      <div class="bwrap">
        <div class="bdot">{APP_ICON}</div>
        <span class="bname">{APP_NAME}</span>
      </div>
      <div style="color:#475569;font-size:.76rem">{APP_TAGLINE}</div>
    </div>
    <div style="height:72px"></div>
    """, unsafe_allow_html=True)

    _, col, _ = st.columns([1, 1.1, 1])
    with col:
        st.markdown(
            f'<div class="auth-logo">'
            f'<span class="ai">{APP_ICON}</span>'
            f'<h1>{APP_NAME}</h1>'
            f'<p>{APP_SUBTITLE}</p>'
            f'</div>',
            unsafe_allow_html=True
        )

        tab_login, tab_register = st.tabs(["  🔐 Login  ", "  ✨ Register  "])

        with tab_login:
            with st.form("login_form"):
                u = st.text_input("Username", placeholder="Your username", key="lu")
                p = st.text_input("Password", type="password", placeholder="Your password", key="lp")
                if st.form_submit_button(f"🚀 Enter {APP_NAME}", use_container_width=True, type="primary"):
                    if u and p:
                        ok, data = login_user(u, p)
                        if ok:
                            st.session_state.logged_in = True
                            st.session_state.user = data
                            st.session_state.friends = []
                            st.rerun()
                        else:
                            st.error("❌ Invalid credentials. Please try again.")
                    else:
                        st.warning("Please fill in all fields.")

        with tab_register:
            with st.form("register_form", clear_on_submit=True):
                nu  = st.text_input("Username", placeholder="Min 3 characters", key="ru")
                ne  = st.text_input("Email (optional)", placeholder="you@college.edu", key="re")
                np_ = st.text_input("Password", type="password", placeholder="Min 6 characters", key="rp")
                nc  = st.text_input("Confirm Password", type="password", placeholder="Repeat password", key="rc")
                if st.form_submit_button("✨ Create Account", use_container_width=True, type="primary"):
                    if not (nu and np_ and nc):
                        st.warning("Please fill all required fields.")
                    elif len(nu) < 3:
                        st.error("Username must be at least 3 characters.")
                    elif len(np_) < 6:
                        st.error("Password must be at least 6 characters.")
                    elif np_ != nc:
                        st.error("Passwords don't match.")
                    else:
                        ok, msg = register_user(nu, np_, ne)
                        st.success(msg) if ok else st.error(msg)

        st.markdown(
            "<div style='text-align:center;margin-top:1rem;color:#475569;font-size:.7rem'>"
            "🔒 Your conversations are private, secure, and never shared</div>",
            unsafe_allow_html=True
        )


# ─── SIDEBAR ──────────────────────────────────────────────────────────────────
def render_sidebar():
    user = st.session_state.user
    un   = user["username"]

    with st.sidebar:
        # User header
        st.markdown(f"""
        <div style="padding:.68rem .95rem;border-bottom:1px solid rgba(99,102,241,.1);margin-bottom:.45rem">
          <div style="display:flex;align-items:center;gap:.52rem">
            <div style="width:33px;height:33px;border-radius:50%;background:linear-gradient(135deg,#6366f1,#10b981);
                        display:flex;align-items:center;justify-content:center;color:white;font-weight:700;font-size:.88rem">
              {un[0].upper()}
            </div>
            <div>
              <div style="font-weight:600;color:#e2e8f0;font-size:.81rem">{un}</div>
              <div style="color:#475569;font-size:.64rem">{APP_NAME} Member 🎓</div>
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("✦ New Chat", use_container_width=True):
            st.session_state.sid           = None
            st.session_state.messages      = []
            st.session_state.conv_hist     = []
            st.session_state.last_em_asked = ""
            st.session_state.active_page   = "chat"
            st.rerun()

        active = st.session_state.active_page
        
        chat_btn_type = "primary" if active == "chat" else "secondary"
        if st.button("💬 Counselor Chat", use_container_width=True, type=chat_btn_type):
            st.session_state.active_page = "chat"
            st.rerun()

        as_btn_type = "primary" if active == "assessment" else "secondary"
        if st.button("📊 Mental Health Check", use_container_width=True, type=as_btn_type):
            st.session_state.active_page = "assessment"
            st.rerun()

        st.markdown("---")

        # ── Emotion journey ──
        em_hist = get_emotion_history(user["id"], 5)
        if em_hist:
            st.markdown('<div style="font-size:.62rem;letter-spacing:.1em;color:#475569;font-weight:700;text-transform:uppercase;margin-bottom:.42rem">Your Emotional Journey</div>', unsafe_allow_html=True)
            seen = set()
            chips = ""
            for e in em_hist:
                em = e.get("emotion", "")
                if em and em not in seen:
                    seen.add(em)
                    ec = ECLASS.get(em, "e-neutral")
                    ei = EICON.get(em, "😐")
                    chips += f'<span class="etag {ec}" style="margin:.08rem">{ei} {em}</span>'
            if chips:
                st.markdown(f"<div style='line-height:2.1'>{chips}</div>", unsafe_allow_html=True)
            st.markdown("---")

        # ── Chat history ──
        st.markdown('<div style="font-size:.62rem;letter-spacing:.1em;color:#475569;font-weight:700;text-transform:uppercase;margin-bottom:.42rem">Chat History</div>', unsafe_allow_html=True)
        sessions = get_sessions(user["id"])
        if sessions:
            for s in sessions[:10]:
                title = (s["title"] or "Chat")[:24]
                label = f"{title}{'...' if len(s['title'] or '') > 24 else ''}"
                btn_type = "primary" if st.session_state.sid == s["id"] else "secondary"
                if st.button(label, key=f"s_{s['id']}", use_container_width=True, type=btn_type):
                    st.session_state.sid      = s["id"]
                    st.session_state.messages = get_messages(s["id"])
                    st.rerun()
        else:
            st.markdown("<div style='color:#475569;font-size:.74rem'>No chats yet — start talking!</div>", unsafe_allow_html=True)

        st.markdown("---")
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user = None
            st.session_state.sid = None
            st.session_state.messages = []
            st.session_state.conv_hist = []
            st.session_state.friends = []
            st.session_state.last_em_asked = ""
            st.rerun()


# ─── CHAT PAGE ────────────────────────────────────────────────────────────────
def page_chat():
    user = st.session_state.user
    un   = user["username"]

    st.markdown(f"""
    <div class="navbar">
      <div class="bwrap">
        <div class="bdot">{APP_ICON}</div>
        <span class="bname">{APP_NAME}</span>
      </div>
      <div class="nright">
        <span class="ubadge">{un[0].upper() + un[1:]}</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    render_sidebar()

    msgs = st.session_state.messages
    st.markdown("<div class='chat-area'>", unsafe_allow_html=True)

    if not msgs:
        st.markdown(f"""
        <div class="wbox">
          <span class="wi">{APP_ICON}</span>
          <h2>Hey {un}, how are you feeling?</h2>
          <p>I'm right here — no judgment, just genuine care. You can type to share how you're feeling.</p>
          <div class="wchips">
            <span class="wchip">💡 Curated Posts</span>
            <span class="wchip">💬 Counselor Chat</span>
            <span class="wchip">🧠 AI Support</span>
            <span class="wchip">🔒 Private & Secure</span>
          </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        for m in msgs:
            role = m.get("role", "ai")
            txt  = clean_text(m.get("content", ""))
            ts   = (m.get("timestamp", ""))[:16]
            sc   = m.get("social_card", "")
            audio_b64 = m.get("audio_b64", "")

            if role == "user":
                with st.container():
                    _, col_msg = st.columns([1, 3])
                    with col_msg:
                        pic_bytes = m.get("photo_bytes")
                        if pic_bytes:
                            st.image(pic_bytes, width=220)
                        st.markdown(
                            '<div style="background:linear-gradient(135deg,#4338ca,#6366f1);'
                            'color:white;padding:.78rem .98rem;border-radius:16px;'
                            'border-bottom-right-radius:4px;line-height:1.67;font-size:.87rem;'
                            'box-shadow:0 4px 15px rgba(99,102,241,.25);'
                            'white-space:pre-wrap;word-wrap:break-word;margin-bottom:.25rem">'
                            + txt + '</div>'
                            + '<div style="font-size:.6rem;color:#475569;text-align:right">' + ts + '</div>',
                            unsafe_allow_html=True
                        )
            elif role == "system":
                st.markdown('<div class="sysnote"><span>' + txt + '</span></div>', unsafe_allow_html=True)
            else:
                with st.container():
                    col_msg, _ = st.columns([3, 1])
                    with col_msg:
                        st.markdown(
                            '<div style="background:rgba(14,21,38,.88);color:#e2e8f0;'
                            'padding:.78rem .98rem;border-radius:16px;'
                            'border:1px solid rgba(99,102,241,.15);'
                            'border-bottom-left-radius:4px;line-height:1.67;font-size:.87rem;'
                            'box-shadow:0 3px 12px rgba(0,0,0,.19);'
                            'white-space:pre-wrap;word-wrap:break-word;margin-bottom:.25rem">'
                            + txt + '</div>'
                            + '<div style="font-size:.6rem;color:#475569">' + ts + '</div>',
                            unsafe_allow_html=True
                        )
                        if sc:
                            st.markdown(sc, unsafe_allow_html=True)
                        if audio_b64:
                            autoplay_tag = "autoplay" if not m.get("_played") else ""
                            m["_played"] = True
                            st.markdown(f'<audio controls {autoplay_tag} style="width: 100%; margin-top: 8px; height: 35px;"><source src="data:audio/mp3;base64,{audio_b64}" type="audio/mp3"></audio>', unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    if "audio_key" not in st.session_state:
        st.session_state.audio_key = 0

    user_audio = st.audio_input("Record your voice...", key=f"audio_{st.session_state.audio_key}")
    if user_audio is not None:
        audio_bytes = user_audio.getvalue()
        st.info("🎙️ Audio captured. Click the button below to send it.")
        if st.button("🎤 Send Voice Message", type="primary", use_container_width=True):
            from voice_engine import transcribe_audio
            txt = transcribe_audio(audio_bytes)
            if txt:
                st.session_state.audio_key += 1
                do_send(txt, is_voice=True)
                st.rerun()
            else:
                st.warning("I couldn't quite hear that. Could you try speaking again?")

    st.markdown("---")

    if "cam_key" not in st.session_state:
        st.session_state.cam_key = 0

    with st.expander("📷 Open Camera (Show me how you feel)", expanded=False):
        user_cam = st.camera_input("Take a photo", label_visibility="collapsed", key=f"cam_{st.session_state.cam_key}")
        if user_cam is not None:
            st.info("📸 Photo captured. Click the button below to analyze and send.")
            if st.button("📤 Send Photo Analysis", type="primary", use_container_width=True):
                pic_bytes = user_cam.getvalue()
                with st.spinner("Analyzing your expression..."):
                    from vision_engine import detect_emotion
                    emotion = detect_emotion(pic_bytes)
                    if emotion:
                        st.session_state.cam_key += 1
                        do_send("*[Sent a photo for analysis]*", face_emotion=emotion, photo_bytes=pic_bytes)
                        st.rerun()

    user_input = st.chat_input(f"Tell me how you're feeling, {un}...")
    if user_input:
        do_send(user_input.strip())


# ─── ASSESSMENT PAGE ──────────────────────────────────────────────────────────
def page_assessment():
    user = st.session_state.user
    un = user["username"]

    st.markdown(f"""
    <div class="navbar">
      <div class="bwrap">
        <div class="bdot">{APP_ICON}</div>
        <span class="bname">{APP_NAME}</span>
      </div>
      <div class="nright">
        <span class="ubadge">{un[0].upper() + un[1:]}</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    render_sidebar()

    st.markdown("<div class='chat-area'>", unsafe_allow_html=True)
    
    tab_new, tab_hist = st.tabs(["📋 Take Assessment", "📜 Past Results"])

    with tab_new:
        st.markdown(f"""
        <div class="as-card">
            <h2 style="font-family:'Cormorant Garamond',serif;font-size:1.8rem;margin-bottom:.5rem">PHQ-9 Depression Screener</h2>
            <p style="color:#475569;font-size:.85rem;line-height:1.5;margin-bottom:1.5rem">
                Over the last <b>2 weeks</b>, how often have you been bothered by any of the following problems?
                <br><br>
                <i>Note: This is a screening tool, not a clinical diagnosis. Please consult a professional if you're concerned.</i>
            </p>
        </div>
        """, unsafe_allow_html=True)

        with st.form("phq9_form"):
            answers = []
            for i, q in enumerate(PHQ9_QUESTIONS):
                st.markdown(f'<div class="as-q">{i+1}. {q}</div>', unsafe_allow_html=True)
                ans = st.radio(f"Select intensity for Q{i+1}", PHQ9_OPTIONS, horizontal=True, label_visibility="collapsed", key=f"q_{i}")
                answers.append(PHQ9_OPTIONS.index(ans))
                st.markdown('<div style="height:1rem"></div>', unsafe_allow_html=True)

            if st.form_submit_button("🚀 Submit Assessment", type="primary", use_container_width=True):
                score, interpretation, advice = calculate_phq9(answers)
                save_assessment(user["id"], "PHQ-9", score, interpretation, answers)
                st.session_state.last_result = {"score": score, "interp": interpretation, "advice": advice}
                st.rerun()

        if "last_result" in st.session_state:
            res = st.session_state.last_result
            st.markdown(f"""
            <div class="as-card" style="border-color:rgba(99,102,241,.4);background:rgba(99,102,241,.05)">
                <div class="as-res">
                    <div class="as-res-h">{res['interp']}</div>
                    <div class="as-res-s">{res['score']}</div>
                    <p style="color:#e2e8f0;font-size:.95rem;line-height:1.6;margin-top:1rem">{res['advice']}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("Done", type="secondary"):
                del st.session_state.last_result
                st.rerun()

    with tab_hist:
        history = get_assessments(user["id"])
        if not history:
            st.markdown("<div style='text-align:center;padding:2rem;color:#475569'>No assessments taken yet.</div>", unsafe_allow_html=True)
        else:
            for h in history:
                st.markdown(f"""
                <div class="as-hist-item">
                    <div>
                        <div style="font-weight:600;color:#e2e8f0;font-size:1rem">{h['interpretation']}</div>
                        <div class="as-hist-date">{h['ts']}</div>
                    </div>
                    <div class="as-hist-score">{h['score']}</div>
                </div>
                """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)
