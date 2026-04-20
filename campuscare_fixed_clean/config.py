# ═══════════════════════════════════════════════════════════════════════════════
# CampusCare AI — config.py
# App-wide constants, CSS, emotion maps, social data, voice/camera responses
# ═══════════════════════════════════════════════════════════════════════════════

import os

# ─── APP IDENTITY ──────────────────────────────────────────────────────────────
APP_NAME     = "CampusCare AI"
APP_ICON     = "🎓"
APP_TAGLINE  = "Your campus mental wellness companion"
APP_SUBTITLE = "A safe, personalized space for students to talk, heal and feel understood"
DB_FILE      = "campuscare.db"

# ─── AI CONFIG ────────────────────────────────────────────────────────────────
COHERE_API_KEY = os.getenv("COHERE_API_KEY")
COHERE_MODEL   = "command-a-03-2025"

# ─── EMOTION MAPS ─────────────────────────────────────────────────────────────
ECLASS = {
    "stressed":  "e-stressed",  "anxious":   "e-anxious",
    "sad":       "e-sad",       "lonely":    "e-lonely",
    "positive":  "e-positive",  "happy":     "e-happy",
    "neutral":   "e-neutral",   "angry":     "e-angry",
    "fearful":   "e-anxious",   "surprised": "e-neutral",
    "tired":     "e-stressed",  "calm":      "e-positive",
}
EICON = {
    "stressed":  "😤", "anxious":   "😰", "sad":      "😢",
    "lonely":    "😔", "positive":  "😊", "happy":    "😄",
    "neutral":   "😐", "angry":     "😠", "fearful":  "😨",
    "surprised": "😲", "tired":     "😴", "calm":     "😌",
}

# ─── PROACTIVE EMOTION QUESTIONS (camera-triggered) ───────────────────────────
EMOTION_Q = {
    "happy":    "Hey, I can see you look really happy right now! 😊 That genuinely makes me happy too. Is there some good news you'd like to share? I'd love to hear what's brightened your day!",
    "positive": "You seem to be in such a good mood today! 🌟 Something wonderful happening? I'd love to know what's putting that energy out there — tell me!",
    "sad":      "Hey... I can see you might be feeling a little down right now 💙 That's completely okay. You don't have to pretend with me. Do you want to tell me what's been weighing on your heart?",
    "stressed": "I can sense you might be carrying some stress right now 😔 That's so tough — and I just want you to know, you don't have to carry it alone. What's been going on lately?",
    "anxious":  "It looks like something might be worrying you right now 😰 I see it, and I want you to know — whatever it is, you're not alone in this. What's on your mind?",
    "angry":    "Hey, it looks like something's really bothering you right now 😤 That feeling is valid — you have every right to feel it. Do you want to talk about what happened?",
    "fearful":  "I can see you seem a little scared or unsettled right now 😨 That must feel really uncomfortable. Can you tell me what's worrying you? I'm right here with you.",
    "lonely":   "I can see you might be feeling a bit lonely right now 💜 Loneliness can feel so heavy and isolating. Want to talk? I'm genuinely here — just for you.",
    "surprised":"You look surprised! 😲 A good surprise or a difficult one? I want to hear everything — what happened?",
    "tired":    "You look really exhausted right now 😴 Are you getting enough rest? When we're this tired, everything feels so much heavier. What's been keeping you up?",
}

# ─── VOICE TONE → OPENING RESPONSE ───────────────────────────────────────────
VOICE_RESP = {
    "tense":  "I could hear some tension in your voice — the words came out with this urgency, like you're carrying something heavy right now. I hear it, and I want you to know that's okay. What's been going on?",
    "sad":    "Your voice sounded a little quiet and heavy just now... almost like you're tired of holding something in. I hear that. I'm right here — do you want to tell me what's been happening?",
    "anxious":"I could hear the worry in your voice — the pace, the way it came out — something's definitely stressing you out. Can you tell me more? What's been building up?",
    "tired":  "Your voice sounded really tired, like you've been running on empty for a while. Are you getting any rest at all? Talk to me — what's been draining you so much?",
    "calm":   "Your voice sounds really calm and grounded today, and honestly that's good to hear. 🌿 How are you really doing though? Anything on your mind you'd like to explore?",
    "hopeful":"There's a lightness in your voice today — something almost hopeful in it. 🌱 I love hearing that. What's been shifting for you? Tell me more.",
}

# ─── SOCIAL FRIEND DATA ───────────────────────────────────────────────────────
# Real public mental health & student wellness pages/accounts on Facebook & Instagram
# These are verified public pages whose posts are openly accessible without login.
FB_FRIENDS = [
    {
        "id": "fb1",
        "name": "NIMHANS Bangalore",
        "av": "NI",
        "platform": "facebook",
        "emotion": "stressed",
        "post": "Exam season is here. Remember: your worth is NOT your grade. Take breaks, breathe, and reach out if the pressure feels too heavy. You are more than your marks. 💙 #StudentMentalHealth",
        "postUrl": "https://www.facebook.com/nimhans.bangalore",
        "profileUrl": "https://www.facebook.com/nimhans.bangalore",
        "handle": "@nimhans.bangalore",
        "verified": True,
        "followers": "82K",
        "category": "Mental Health Hospital"
    },
    {
        "id": "fb2",
        "name": "iCall – TISS",
        "av": "iC",
        "platform": "facebook",
        "emotion": "anxious",
        "post": "Feeling overwhelmed, anxious or just not okay? You don't have to explain yourself to anyone. Our counsellors are here to listen — free, confidential, non-judgmental. Call 9152987821. 💚",
        "postUrl": "https://www.facebook.com/iCallTISS",
        "profileUrl": "https://www.facebook.com/iCallTISS",
        "handle": "@iCallTISS",
        "verified": True,
        "followers": "38K",
        "category": "Free Student Counselling"
    },
    {
        "id": "fb3",
        "name": "The Live Love Laugh Foundation",
        "av": "LL",
        "platform": "facebook",
        "emotion": "sad",
        "post": "Feeling low, empty, or disconnected from people around you? That's depression, and it's more common in students than you think. Talking about it is the first brave step. We're here. 🌸",
        "postUrl": "https://www.facebook.com/thelivelovelaugh",
        "profileUrl": "https://www.facebook.com/thelivelovelaugh",
        "handle": "@thelivelovelaugh",
        "verified": True,
        "followers": "620K",
        "category": "Mental Health NGO (India)"
    },
    {
        "id": "fb4",
        "name": "Vandrevala Foundation",
        "av": "VF",
        "platform": "facebook",
        "emotion": "lonely",
        "post": "Loneliness during college is real and deeply painful. You don't need a reason to feel isolated — and you don't need to earn help. Reach us 24/7: 1860-2662-345. Someone is always here. 💛",
        "postUrl": "https://www.facebook.com/VandrevalaFoundation",
        "profileUrl": "https://www.facebook.com/VandrevalaFoundation",
        "handle": "@VandrevalaFoundation",
        "verified": True,
        "followers": "95K",
        "category": "24/7 Mental Health Helpline"
    },
    {
        "id": "fb5",
        "name": "YourDOST",
        "av": "YD",
        "platform": "facebook",
        "emotion": "stressed",
        "post": "It's okay to not have it all together. 3AM panic before a submission, crying in the bathroom between classes — you're not weak. You're human. Talk to someone. 💬 #StudentLife #MentalHealth",
        "postUrl": "https://www.facebook.com/yourdost",
        "profileUrl": "https://www.facebook.com/yourdost",
        "handle": "@yourdost",
        "verified": True,
        "followers": "210K",
        "category": "Student Wellness Platform"
    },
]

IG_FRIENDS = [
    {
        "id": "ig1",
        "name": "Humans of Bombay",
        "av": "HB",
        "platform": "instagram",
        "emotion": "sad",
        "post": "\"I failed my sem exam and told no one for 3 weeks. I was so ashamed. But my roommate noticed something was off and just sat with me one evening. He didn't say anything. Just sat. That silence saved me.\" — Student, Mumbai 🌊",
        "postUrl": "https://www.instagram.com/humansofbombay/",
        "profileUrl": "https://www.instagram.com/humansofbombay/",
        "handle": "@humansofbombay",
        "verified": True,
        "followers": "1.4M",
        "category": "Real Student Stories"
    },
    {
        "id": "ig2",
        "name": "The Healthy Indian Project",
        "av": "TH",
        "platform": "instagram",
        "emotion": "anxious",
        "post": "Anxiety before internship season is REAL. You're not being dramatic. Your nervous system is doing what it's designed to do under pressure. Here's a 4-7-8 breathing trick that actually helps: Inhale 4s → Hold 7s → Exhale 8s. Try it now. 🌬️ #AnxietyRelief #CampusLife",
        "postUrl": "https://www.instagram.com/thehealthyindianproject/",
        "profileUrl": "https://www.instagram.com/thehealthyindianproject/",
        "handle": "@thehealthyindianproject",
        "verified": True,
        "followers": "330K",
        "category": "Health & Wellness"
    },
    {
        "id": "ig3",
        "name": "Kaha Mind",
        "av": "KM",
        "platform": "instagram",
        "emotion": "stressed",
        "post": "The silent signs of burnout students ignore: can't start tasks even though you want to, everything feels meaningless, you're not sad but you're not okay either. This is your sign to slow down. Rest is not laziness. 🌿 #CollegeBurnout #MindMatters",
        "postUrl": "https://www.instagram.com/kahamind/",
        "profileUrl": "https://www.instagram.com/kahamind/",
        "handle": "@kahamind",
        "verified": True,
        "followers": "68K",
        "category": "Mental Wellness App (India)"
    },
    {
        "id": "ig4",
        "name": "Nimhans Centre – Official",
        "av": "NC",
        "platform": "instagram",
        "emotion": "lonely",
        "post": "Hostel loneliness hits different at 11pm when everyone seems to have a group except you. It's more common than anyone admits. You are not invisible. You are not broken. You just haven't found your people yet — and that takes time. 💜 #HostelLife #StudentMentalHealth",
        "postUrl": "https://www.instagram.com/nimhans_official/",
        "profileUrl": "https://www.instagram.com/nimhans_official/",
        "handle": "@nimhans_official",
        "verified": True,
        "followers": "112K",
        "category": "Mental Health Authority"
    },
]

# ─── APP CSS ──────────────────────────────────────────────────────────────────
APP_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;600&family=DM+Sans:wght@300;400;500;600&display=swap');
*{box-sizing:border-box}
header,footer,.stAppDeployButton,.stAppHeader,#MainMenu{display:none!important}
.block-container{padding:0!important;margin:0!important;max-width:100%!important}
html,body,.main{background:#06091a!important;color:#e2e8f0!important;font-family:'DM Sans',sans-serif!important;min-height:100vh}
body::before{content:'';position:fixed;inset:0;background:radial-gradient(ellipse at 12% 55%,rgba(99,102,241,.08) 0%,transparent 50%),radial-gradient(ellipse at 88% 12%,rgba(16,185,129,.06) 0%,transparent 45%),radial-gradient(ellipse at 58% 88%,rgba(139,92,246,.07) 0%,transparent 42%);pointer-events:none;z-index:0}

.navbar{position:fixed;top:0;left:0;right:0;background:rgba(6,9,26,.97);backdrop-filter:blur(20px);border-bottom:1px solid rgba(99,102,241,.13);padding:.68rem 1.8rem;display:flex;align-items:center;justify-content:space-between;z-index:9999}
.bwrap{display:flex;align-items:center;gap:.6rem}
.bdot{width:30px;height:30px;background:linear-gradient(135deg,#6366f1,#10b981);border-radius:9px;display:flex;align-items:center;justify-content:center;font-size:.9rem}
.bname{font-family:'Cormorant Garamond',serif;font-size:1.35rem;font-weight:600;background:linear-gradient(135deg,#818cf8,#34d399);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.nright{display:flex;align-items:center;gap:.55rem}
.np{padding:.17rem .52rem;border-radius:12px;font-size:.66rem;font-weight:600}
.npg{background:rgba(16,185,129,.1);border:1px solid rgba(16,185,129,.27);color:#34d399}
.npp{background:rgba(99,102,241,.1);border:1px solid rgba(99,102,241,.27);color:#818cf8}
.npr{background:rgba(239,68,68,.1);border:1px solid rgba(239,68,68,.27);color:#ef4444}
.ubadge{background:linear-gradient(135deg,#6366f1,#8b5cf6);color:white;padding:.2rem .62rem;border-radius:20px;font-weight:600;font-size:.72rem}

[data-testid="stSidebar"]{background:rgba(6,9,26,.98)!important;border-right:1px solid rgba(99,102,241,.11)!important}
[data-testid="stSidebar"] .stButton>button{background:rgba(99,102,241,.07)!important;border:1px solid rgba(99,102,241,.14)!important;color:#a5b4fc!important;border-radius:10px!important;font-size:.78rem!important;width:100%!important;text-align:left!important;padding:.38rem .72rem!important;transition:all .2s!important;font-family:'DM Sans',sans-serif!important}
[data-testid="stSidebar"] .stButton>button:hover{background:rgba(99,102,241,.15)!important;border-color:rgba(99,102,241,.34)!important}
.slbl{font-size:.62rem;letter-spacing:.1em;color:#253040;font-weight:700;text-transform:uppercase;margin-bottom:.42rem}
.conn-ok{padding:.3rem .62rem;border-radius:9px;font-size:.72rem;font-weight:600;margin-bottom:.3rem;display:flex;align-items:center;gap:.38rem}

.fcard{background:rgba(14,21,38,.62);border:1px solid rgba(99,102,241,.1);border-radius:11px;padding:.58rem .72rem;margin-bottom:.36rem;transition:border .18s}
.fcard:hover{border-color:rgba(99,102,241,.25)}
.fhead{display:flex;align-items:center;gap:.45rem;margin-bottom:.22rem}
.fav{width:25px;height:25px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:.56rem;font-weight:700;color:white;flex-shrink:0}
.fn{font-size:.74rem;font-weight:600;color:#e2e8f0;flex:1}
.etag{font-size:.58rem;padding:.07rem .36rem;border-radius:20px;font-weight:600}
.fp{font-size:.68rem;color:#3d5068;line-height:1.38;margin-bottom:.26rem;font-style:italic}
.fls{display:flex;gap:.3rem}
.lp{font-size:.59rem;padding:.09rem .4rem;border-radius:7px;border:1px solid rgba(99,102,241,.19);color:#818cf8;text-decoration:none;background:rgba(99,102,241,.06);transition:all .14s}
.lp:hover{background:rgba(99,102,241,.17)}

.e-stressed{background:rgba(239,68,68,.1);color:#ef4444;border:1px solid rgba(239,68,68,.22)}
.e-anxious{background:rgba(251,191,36,.1);color:#fbbf24;border:1px solid rgba(251,191,36,.22)}
.e-sad{background:rgba(96,165,250,.1);color:#60a5fa;border:1px solid rgba(96,165,250,.22)}
.e-lonely{background:rgba(139,92,246,.1);color:#8b5cf6;border:1px solid rgba(139,92,246,.22)}
.e-positive{background:rgba(16,185,129,.1);color:#10b981;border:1px solid rgba(16,185,129,.22)}
.e-happy{background:rgba(16,185,129,.1);color:#10b981;border:1px solid rgba(16,185,129,.22)}
.e-neutral{background:rgba(100,116,139,.1);color:#94a3b8;border:1px solid rgba(100,116,139,.22)}
.e-angry{background:rgba(239,68,68,.1);color:#ef4444;border:1px solid rgba(239,68,68,.22)}

.chat-area{padding:1.3rem 1.7rem;padding-top:78px;padding-bottom:90px}
.mrow{display:flex;width:100%;margin-bottom:1.05rem;align-items:flex-end;gap:.5rem;animation:fuA .28s ease}
@keyframes fuA{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:translateY(0)}}
.mav{width:30px;height:30px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:.8rem;flex-shrink:0;font-weight:700}
.mbub{padding:.78rem .98rem;border-radius:16px;line-height:1.67;max-width:65%;word-wrap:break-word;font-size:.87rem;white-space:pre-wrap}
.mmeta{font-size:.6rem;color:#1a2535;margin-top:.17rem}
.urow{justify-content:flex-end}
.urow .mav{background:linear-gradient(135deg,#6366f1,#8b5cf6);order:2;color:white}
.urow .mbub{background:linear-gradient(135deg,#4338ca,#6366f1);color:white;border-bottom-right-radius:4px;box-shadow:0 4px 15px rgba(99,102,241,.25)}
.urow .mmeta{text-align:right}
.airow .mav{background:linear-gradient(135deg,#10b981,#059669);color:white}
.airow .mbub{background:rgba(14,21,38,.88);color:#e2e8f0;border:1px solid rgba(99,102,241,.11);border-bottom-left-radius:4px;box-shadow:0 3px 12px rgba(0,0,0,.19)}

/* Doctor suggestion cards */
.scard{background:rgba(99,102,241,.05);border:1px solid rgba(99,102,241,.17);border-radius:11px;padding:.58rem .75rem;margin-top:.42rem}
.scard-t{color:#6366f1;font-weight:700;font-size:.66rem;margin-bottom:.28rem;letter-spacing:.03em}
.spr{display:flex;align-items:center;gap:.42rem;padding:.26rem .42rem;background:rgba(14,21,38,.52);border-radius:7px;margin-bottom:.14rem}
.spt{color:#94a3b8;flex:1;font-size:.68rem}
.olink{font-size:.58rem;padding:.09rem .38rem;border-radius:6px;border:1px solid rgba(99,102,241,.27);color:#818cf8;text-decoration:none;background:rgba(99,102,241,.08);white-space:nowrap}
.olink:hover{background:rgba(99,102,241,.21)}

/* Doctor card styles */
.doc-card{background:rgba(14,21,38,.7);border:1px solid rgba(16,185,129,.18);border-radius:12px;padding:.7rem .9rem;margin-bottom:.42rem;transition:border .2s}
.doc-card:hover{border-color:rgba(16,185,129,.38)}
.doc-header{display:flex;align-items:center;gap:.52rem;margin-bottom:.32rem}
.doc-avatar{width:36px;height:36px;border-radius:50%;background:linear-gradient(135deg,#10b981,#059669);display:flex;align-items:center;justify-content:center;font-size:.85rem;font-weight:700;color:white;flex-shrink:0}
.doc-name{font-size:.82rem;font-weight:600;color:#e2e8f0}
.doc-spec{font-size:.68rem;color:#10b981;font-weight:500}
.doc-hospital{font-size:.67rem;color:#3d5068;margin-top:.1rem}
.doc-tags{display:flex;gap:.3rem;flex-wrap:wrap;margin-top:.28rem}
.doc-tag{font-size:.59rem;padding:.08rem .38rem;border-radius:20px;background:rgba(99,102,241,.09);border:1px solid rgba(99,102,241,.2);color:#818cf8}
.doc-contact{display:flex;gap:.3rem;margin-top:.32rem}
.doc-btn{font-size:.6rem;padding:.12rem .42rem;border-radius:7px;text-decoration:none;font-weight:600;transition:all .15s}
.doc-btn-call{background:rgba(16,185,129,.12);border:1px solid rgba(16,185,129,.3);color:#34d399}
.doc-btn-call:hover{background:rgba(16,185,129,.25)}
.doc-btn-map{background:rgba(99,102,241,.1);border:1px solid rgba(99,102,241,.27);color:#818cf8}
.doc-btn-map:hover{background:rgba(99,102,241,.22)}

.vbadge{display:inline-flex;align-items:center;gap:.32rem;background:rgba(239,68,68,.08);border:1px solid rgba(239,68,68,.2);border-radius:9px;padding:.28rem .56rem;margin-bottom:.28rem;font-size:.69rem;color:#ef4444}
.tchip{display:inline-flex;align-items:center;gap:.26rem;font-size:.62rem;padding:.11rem .42rem;border-radius:20px;background:rgba(139,92,246,.08);border:1px solid rgba(139,92,246,.19);color:#a78bfa;margin-right:.22rem}
.sysnote{text-align:center;margin:.55rem 0}
.sysnote span{font-size:.7rem;color:#253040;background:rgba(14,21,38,.5);padding:.22rem .7rem;border-radius:20px}

.tydot{display:inline-block;width:7px;height:7px;border-radius:50%;background:#475569;margin:0 2px;animation:tyB 1.1s infinite}
.tydot:nth-child(2){animation-delay:.18s}.tydot:nth-child(3){animation-delay:.36s}
@keyframes tyB{0%,80%,100%{transform:translateY(0);background:#475569}40%{transform:translateY(-7px);background:#6366f1}}

.wbox{text-align:center;padding:2.8rem 2rem 2rem}
.wbox .wi{font-size:3rem;display:inline-block;animation:flt 3s ease-in-out infinite;margin-bottom:.45rem}
@keyframes flt{0%,100%{transform:translateY(0)}50%{transform:translateY(-9px)}}
.wbox h2{font-family:'Cormorant Garamond',serif;font-size:1.62rem;font-weight:600;background:linear-gradient(135deg,#818cf8,#34d399);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;margin:.18rem 0}
.wbox p{color:#3d5068;font-size:.83rem;max-width:400px;margin:.38rem auto 0;line-height:1.62}
.wchips{display:flex;gap:.42rem;flex-wrap:wrap;justify-content:center;margin-top:.9rem}
.wchip{font-size:.66rem;padding:.18rem .58rem;border-radius:20px;border:1px solid rgba(99,102,241,.19);background:rgba(99,102,241,.06);color:#818cf8}

.auth-logo{text-align:center;margin-bottom:1.45rem}
.auth-logo .ai{font-size:2.7rem;display:block;margin-bottom:.38rem}
.auth-logo h1{font-family:'Cormorant Garamond',serif;font-size:1.85rem;margin:0 0 .22rem;background:linear-gradient(135deg,#818cf8,#34d399);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.as-card{background:rgba(14,21,38,.75);border:1px solid rgba(99,102,241,.15);border-radius:20px;padding:2rem;margin-bottom:1.5rem;box-shadow:0 10px 30px rgba(0,0,0,.25)}
.as-q{font-size:1.05rem;font-weight:500;color:#e2e8f0;margin-bottom:1.2rem;line-height:1.5}
.as-res{text-align:center;padding:1.5rem;border-radius:16px;margin-top:2rem}
.as-res-h{font-family:'Cormorant Garamond',serif;font-size:2rem;font-weight:600;margin-bottom:.5rem}
.as-res-s{font-size:3rem;font-weight:700;color:#6366f1;margin-bottom:1rem}
.as-hist-item{background:rgba(14,21,38,.5);border:1px solid rgba(99,102,241,.1);border-radius:12px;padding:1rem;margin-bottom:.8rem;display:flex;justify-content:space-between;align-items:center}
.as-hist-date{font-size:.75rem;color:#475569}
.as-hist-score{font-weight:700;color:#818cf8;font-size:1.1rem}
</style>
"""

# ─── EMOTION SUGGESTION POSTS ─────────────────────────────────────────────────
# Shown after every AI reply — no login required to open
EMOTION_POSTS = {
    "stressed": [
        {"title": "5-Minute Desk Breathing Reset", "emoji": "🌬️",
         "summary": "A quick breathing pattern to calm your nervous system instantly — no experience needed.",
         "url": "https://www.headspace.com/meditation/breathing-exercises",
         "tag": "Mindfulness"},
        {"title": "Why Exam Stress Feels Physical", "emoji": "🧠",
         "summary": "Science explains why stress causes headaches and chest tightness — and how to interrupt it.",
         "url": "https://www.verywellmind.com/signs-you-are-too-stressed-4065882",
         "tag": "Science"},
        {"title": "The Pomodoro Technique for Overwhelm", "emoji": "🍅",
         "summary": "Break impossible tasks into 25-minute chunks. Students swear by this method.",
         "url": "https://todoist.com/productivity-methods/pomodoro-technique",
         "tag": "Productivity"},
    ],
    "anxious": [
        {"title": "Grounding: The 5-4-3-2-1 Technique", "emoji": "🌿",
         "summary": "Bring your mind back to the present moment with this sensory anchor exercise.",
         "url": "https://www.healthline.com/health/grounding-techniques",
         "tag": "Anxiety Relief"},
        {"title": "Understanding Social Anxiety in College", "emoji": "💬",
         "summary": "You're not alone — 20% of college students experience social anxiety. Here's what helps.",
         "url": "https://adaa.org/learn-from-us/from-the-experts/blog-posts/consumer/social-anxiety-disorder-more-just-shyness",
         "tag": "Awareness"},
        {"title": "Box Breathing for Instant Calm", "emoji": "📦",
         "summary": "The Navy SEAL technique that works in under 2 minutes for any stressful situation.",
         "url": "https://www.healthline.com/health/box-breathing",
         "tag": "Technique"},
    ],
    "sad": [
        {"title": "Why Crying Is Actually Good For You", "emoji": "💧",
         "summary": "Research shows crying releases stress hormones. Letting yourself feel is strength, not weakness.",
         "url": "https://www.healthline.com/health/crying",
         "tag": "Emotional Health"},
        {"title": "Behavioral Activation: Moving Through Low Moods", "emoji": "🚶",
         "summary": "A CBT technique that gently gets you doing small things when everything feels heavy.",
         "url": "https://www.psychologytools.com/resource/behavioral-activation-for-depression",
         "tag": "CBT"},
        {"title": "How to Talk to a Friend About How You Feel", "emoji": "🤝",
         "summary": "Reaching out is hard. Here's a gentle guide to opening up without feeling vulnerable.",
         "url": "https://www.nami.org/Your-Journey/Individuals-with-Mental-Illness/Navigating-a-Mental-Health-Crisis",
         "tag": "Connection"},
    ],
    "lonely": [
        {"title": "Making Friends in College: A Realistic Guide", "emoji": "🌱",
         "summary": "Why making friends feels harder than expected, and 7 science-backed ways to genuinely connect.",
         "url": "https://www.psychologytoday.com/intl/blog/the-athletes-way/202109/the-neuroscience-loneliness",
         "tag": "Connection"},
        {"title": "The Difference Between Alone and Lonely", "emoji": "🌙",
         "summary": "Understanding your own need for solitude vs. loneliness can change how you approach it.",
         "url": "https://www.verywellmind.com/loneliness-causes-effects-and-treatments-2795749",
         "tag": "Self-Awareness"},
        {"title": "Online Communities for Students Who Feel Isolated", "emoji": "💻",
         "summary": "Safe, judgment-free spaces where students share struggles and support each other daily.",
         "url": "https://www.reddit.com/r/mentalhealth/",
         "tag": "Community"},
    ],
    "angry": [
        {"title": "The Anger Iceberg — What's Really Underneath", "emoji": "🧊",
         "summary": "Anger is often the visible tip. This guide helps identify the deeper feeling beneath it.",
         "url": "https://www.psychologytoday.com/intl/blog/what-mentally-strong-people-dont-do/201601/10-signs-you-might-be-repressing-anger",
         "tag": "Insight"},
        {"title": "Physical Ways to Release Anger Safely", "emoji": "🥊",
         "summary": "Screaming into a pillow, running, or cold water — science-backed anger release techniques.",
         "url": "https://www.healthline.com/health/how-to-control-your-anger",
         "tag": "Release"},
        {"title": "Setting Boundaries Without Guilt", "emoji": "🚧",
         "summary": "If someone keeps triggering your anger, this guide helps you set firm, respectful limits.",
         "url": "https://www.verywellmind.com/how-to-set-limits-with-others-3144739",
         "tag": "Relationships"},
    ],
    "happy": [
        {"title": "How to Savour Good Moments (It's a Skill)", "emoji": "✨",
         "summary": "Positive psychology research shows we can train ourselves to hold onto good feelings longer.",
         "url": "https://www.berkeley.edu/news/media/releases/2007/03/19_savoring.shtml",
         "tag": "Positive Psychology"},
        {"title": "Gratitude Journaling — Why It Actually Works", "emoji": "📓",
         "summary": "Writing 3 good things daily rewires your brain's negativity bias. Start tonight.",
         "url": "https://ggia.berkeley.edu/practice/gratitude_journal",
         "tag": "Journaling"},
        {"title": "How to Share Your Joy With Others", "emoji": "🌟",
         "summary": "Research on 'capitalization' — sharing good news actually multiplies the positive feeling.",
         "url": "https://www.psychologytoday.com/intl/blog/between-you-and-me/200908/the-importance-sharing-good-news",
         "tag": "Social"},
    ],
    "tired": [
        {"title": "Sleep Hygiene for Students Who Can't Sleep", "emoji": "🛌",
         "summary": "The 10 evidence-based habits that help student brains actually rest and recover.",
         "url": "https://www.sleepfoundation.org/sleep-hygiene",
         "tag": "Sleep"},
        {"title": "Energy Management vs. Time Management", "emoji": "⚡",
         "summary": "Stop managing time. Start managing energy — the shift that actually prevents burnout.",
         "url": "https://hbr.org/2007/10/manage-your-energy-not-your-time",
         "tag": "Productivity"},
        {"title": "Why You Feel Exhausted Even After Sleeping", "emoji": "😴",
         "summary": "Mental exhaustion is real. Understanding it is the first step to actually recovering.",
         "url": "https://www.healthline.com/health/mental-exhaustion",
         "tag": "Health"},
    ],
    "fearful": [
        {"title": "Understanding the Fear Response in Your Brain", "emoji": "🧬",
         "summary": "The amygdala, fight-or-flight, and why fear can feel so physical and overwhelming.",
         "url": "https://www.verywellmind.com/understanding-the-fight-or-flight-response-2795177",
         "tag": "Neuroscience"},
        {"title": "Exposure Therapy: Facing Fears Step by Step", "emoji": "🪜",
         "summary": "The gold-standard psychological approach to gradually overcoming what scares you.",
         "url": "https://www.apa.org/ptsd-guideline/patients-and-families/exposure-therapy",
         "tag": "Therapy"},
        {"title": "Courage Isn't the Absence of Fear", "emoji": "🦁",
         "summary": "A compassionate read on doing brave things while still being afraid — and why that's okay.",
         "url": "https://www.psychologytoday.com/intl/blog/hide-and-seek/201205/what-is-courage",
         "tag": "Inspiration"},
    ],
    "neutral": [
        {"title": "Mental Health Check-In: How Are You Really?", "emoji": "🔍",
         "summary": "A gentle self-assessment to understand your current mental wellness state.",
         "url": "https://www.mind.org.uk/information-support/tips-for-everyday-living/wellbeing/wellbeing/",
         "tag": "Self-Care"},
        {"title": "Building Emotional Resilience as a Student", "emoji": "💪",
         "summary": "Practical skills to build your inner buffer before life gets overwhelming.",
         "url": "https://www.apa.org/topics/resilience/guide",
         "tag": "Growth"},
        {"title": "10-Minute Morning Routine for Better Mental Health", "emoji": "☀️",
         "summary": "Small habits that compound — science says mornings set your emotional tone for the day.",
         "url": "https://www.healthline.com/health/mental-health/mental-health-tips",
         "tag": "Habits"},
    ],
}
