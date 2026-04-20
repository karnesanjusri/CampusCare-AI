# ═══════════════════════════════════════════════════════════════════════════════
# CampusCare AI — components.py
# Reusable UI components: doctor cards, social cards, posts
# ═══════════════════════════════════════════════════════════════════════════════

import re
from config import ECLASS, EICON, APP_NAME, EMOTION_POSTS


# ─── EMOTION SUGGESTION POSTS BUILDER ────────────────────────────────────────
def build_suggestion_posts(emotion: str) -> str:
    """Build suggestion post cards for the detected emotion. No login required."""
    posts = EMOTION_POSTS.get(emotion, EMOTION_POSTS.get("neutral", []))
    if not posts:
        return ""

    WRAP  = ('background:rgba(16,185,129,.04);border:1px solid rgba(16,185,129,.14);'
             'border-radius:13px;padding:.65rem .8rem;margin-top:.5rem;')
    TITLE = 'color:#10b981;font-weight:700;font-size:.67rem;margin-bottom:.38rem;letter-spacing:.02em;display:flex;align-items:center;gap:.35rem;'
    CARD  = ('display:flex;align-items:flex-start;gap:.45rem;padding:.32rem .45rem;'
             'background:rgba(14,21,38,.55);border-radius:9px;margin-bottom:.15rem;'
             'border:1px solid rgba(99,102,241,.09);transition:border .15s;')
    EMJ   = 'font-size:1.1rem;flex-shrink:0;margin-top:.05rem;'
    INFO  = 'flex:1;min-width:0;'
    TT    = 'color:#e2e8f0;font-size:.71rem;font-weight:600;line-height:1.3;margin-bottom:.08rem;'
    SM    = 'color:#475569;font-size:.63rem;line-height:1.38;'
    TAG   = ('display:inline-block;font-size:.56rem;padding:.04rem .3rem;border-radius:10px;'
             'background:rgba(99,102,241,.1);border:1px solid rgba(99,102,241,.2);'
             'color:#818cf8;margin-top:.1rem;')
    LINK  = ('display:inline-block;margin-top:.22rem;font-size:.6rem;padding:.1rem .4rem;'
             'border-radius:6px;text-decoration:none;border:1px solid rgba(16,185,129,.27);'
             'color:#34d399;background:rgba(16,185,129,.07);white-space:nowrap;'
             'font-weight:600;flex-shrink:0;align-self:center;')

    cards = ""
    for p in posts:
        cards += (
            f'<div style="{CARD}">'
            f'<span style="{EMJ}">{p["emoji"]}</span>'
            f'<div style="{INFO}">'
            f'<div style="{TT}">{p["title"]}</div>'
            f'<div style="{SM}">{p["summary"]}</div>'
            f'<span style="{TAG}">{p["tag"]}</span>'
            f'</div>'
            f'<a style="{LINK}" href="{p["url"]}" target="_blank">Read ↗</a>'
            f'</div>'
        )

    return (
        f'<div style="{WRAP}">'
        f'<div style="{TITLE}">💡 Resources for when you\'re feeling {emotion}:</div>'
        f'{cards}'
        f'</div>'
    )


# ─── SOCIAL CARD BUILDER (fully inline styles) ────────────────────────────────
def build_social_card(friends_list: list) -> str:
    """Build 'you're not alone' card with fully inlined styles."""
    if not friends_list:
        return ""

    WRAP  = ('background:rgba(99,102,241,.05);border:1px solid rgba(99,102,241,.18);'
             'border-radius:13px;padding:.65rem .8rem;margin-top:.42rem;')
    TITLE = 'color:#6366f1;font-weight:700;font-size:.67rem;margin-bottom:.32rem;letter-spacing:.02em;'
    ROW   = ('display:flex;align-items:center;gap:.4rem;padding:.26rem .42rem;'
             'background:rgba(14,21,38,.5);border-radius:7px;margin-bottom:.12rem;')
    ICN   = 'font-size:.8rem;flex-shrink:0;'
    TXT   = 'color:#94a3b8;font-size:.68rem;flex:1;line-height:1.4;'
    LINK  = ('font-size:.6rem;padding:.1rem .4rem;border-radius:6px;text-decoration:none;'
             'border:1px solid rgba(99,102,241,.27);color:#818cf8;'
             'background:rgba(99,102,241,.08);white-space:nowrap;flex-shrink:0;')

    refs = ""
    for f in friends_list:
        is_fb   = f.get("platform") == "facebook"
        pi      = "📘" if is_fb else "📸"
        post    = f['post'][:100] + ("..." if len(f['post']) > 100 else "")
        name    = f['name']
        url     = f.get('postUrl', '#')
        handle  = f.get('handle', '')
        followers = f.get('followers', '')
        verified  = ' <span style="color:#10b981;font-size:.6rem">✓ Verified</span>' if f.get('verified') else ''
        category  = f.get('category', '')
        meta = ""
        if handle or followers:
            meta = (f'<div style="font-size:.58rem;color:#475569;margin-bottom:.08rem">'
                    f'{handle}{" · " + followers + " followers" if followers else ""}'
                    f'{" · " + category if category else ""}</div>')
        refs += (f'<div style="{ROW}">'
                 f'<span style="{ICN}">{pi}</span>'
                 f'<div style="flex:1;min-width:0">'
                 f'<div style="font-size:.68rem;font-weight:600;color:#e2e8f0">{name}{verified}</div>'
                 f'{meta}'
                 f'<div style="color:#94a3b8;font-size:.67rem;line-height:1.4">&ldquo;{post}&rdquo;</div>'
                 f'</div>'
                 f'<a style="{LINK}" href="{url}" target="_blank">View ↗</a>'
                 f'</div>')

    return (f'<div style="{WRAP}">'
            f'<div style="{TITLE}">💡 Wellness pages relevant to how you\'re feeling:</div>'
            f'{refs}</div>')


# ─── FIND RELEVANT FRIENDS ────────────────────────────────────────────────────
def find_relevant_friends(text: str, emotion: str, friends: list) -> list:
    if not friends:
        return []
    kws = set(w.lower() for w in re.split(r'\W+', text) if len(w) > 3)
    emotion_kws = {
        "stressed": ["overwhelm", "stress", "tired", "pressure"],
        "anxious":  ["anxiety", "worry", "panic", "nervou"],
        "sad":      ["sad", "crying", "empty", "miss", "low"],
        "lonely":   ["alone", "lonely", "isolated", "nobody"],
        "happy":    ["happy", "great", "excited", "good"],
    }.get(emotion, [])

    scored = []
    for f in friends:
        fw    = set(w.lower() for w in re.split(r'\W+', f.get("post", "")) if len(w) > 3)
        score = len(kws & fw)
        if emotion and f.get("emotion") == emotion:
            score += 2
        if any(k in f.get("post", "").lower() for k in emotion_kws):
            score += 1
        if score > 0:
            scored.append((score, f))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [f for _, f in scored[:2]]
