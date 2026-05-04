import html
import random

import streamlit as st

from journal_storage import delete_entry, load_entries, save_entry
from ui_theme import inject_3d_theme

inject_3d_theme()

PROMPTS = [
    "What's one tiny thing that actually went okay today — even 1% okay?",
    "If your brain were a roommate, what would it not stop talking about?",
    "What do you wish someone would say to you right now? (You can write it here.)",
    "Dump the to-do list from your head. No fixing — just listing.",
    "What scared you today, and what part of you was trying to stay safe?",
    "One sentence your future self might thank you for writing down.",
    "Something you're proud of that you'd never post online.",
    "The thing you're avoiding — just name it. You don't have to solve it.",
    "Three feelings, no explanations: ______ , ______ , ______",
    "If today had a colour, what would it be — and why?",
]

STICKERS = ["✨", "🌿", "☁️", "📝", "💭", "🫧", "🌙", "🍵"]


def _next_prompt() -> None:
    st.session_state.journal_prompt = random.choice(PROMPTS)
    st.session_state.desk_sticker = random.choice(STICKERS)


def _clear_box() -> None:
    st.session_state.journal_widget_id = st.session_state.get("journal_widget_id", 0) + 1


if "journal_prompt" not in st.session_state:
    _next_prompt()
if "desk_sticker" not in st.session_state:
    st.session_state.desk_sticker = random.choice(STICKERS)
if "journal_widget_id" not in st.session_state:
    st.session_state.journal_widget_id = 0

if st.session_state.pop("journal_saved_flash", None):
    st.success("✅ Saved safely on this device. That took courage.")
    st.balloons()

st.markdown('<span class="glow-pill">Your words, your space</span>', unsafe_allow_html=True)

sticker = st.session_state.desk_sticker
st.markdown(
    f"""
    <div class="journal-frame">
        <p class="journal-title">{sticker} Mind Desk</p>
        <p class="journal-whisper">
            This is your private corner — no grades, no rules, no audience.
            Write nonsense, poetry, a rant, or just one word.
            Everything you type here stays <strong>only on this device</strong> and is never shared anywhere.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("&nbsp;", unsafe_allow_html=True)

col_prompt, col_shuffle = st.columns([5, 1])
with col_prompt:
    st.markdown(
        f'<div class="prompt-box">💬 <strong>Writing nudge:</strong> {st.session_state.journal_prompt}</div>',
        unsafe_allow_html=True,
    )
with col_shuffle:
    st.markdown("<br/>", unsafe_allow_html=True)
    if st.button("✨ New idea", use_container_width=True):
        _next_prompt()
        st.rerun()

_wid = st.session_state.journal_widget_id
_journal_key = f"journal_body_{_wid}"
st.text_area(
    "Write here",
    height=240,
    placeholder="Start typing… typos are welcome. Rambling is welcome. Silence after typing is welcome.",
    label_visibility="collapsed",
    key=_journal_key,
)

c_save, c_clear = st.columns(2)
with c_save:
    save_clicked = st.button("💾 Save this moment", type="primary", use_container_width=True)
with c_clear:
    st.button("🗑️ Clear the box (doesn't delete saved notes)", use_container_width=True, on_click=_clear_box)

if save_clicked:
    text = (st.session_state.get(_journal_key) or "").strip()
    if not text:
        st.warning("The box is empty — maybe you just needed a quiet moment. Come back when words show up. 💛")
    else:
        save_entry(text)
        st.session_state.journal_saved_flash = True
        st.session_state.journal_widget_id = _wid + 1
        st.rerun()

st.markdown('<hr class="soft-3d"/>', unsafe_allow_html=True)

st.subheader("📖 Your recent scribbles")
entries = load_entries()
if not entries:
    st.markdown(
        '<p style="color:#475569; font-style:italic;">Nothing here yet — your first note will appear here when you save it.</p>',
        unsafe_allow_html=True,
    )
else:
    for i, entry in enumerate(entries[:25]):
        raw_ts = entry.get("ts", "")
        friendly_ts = raw_ts.replace("T", " at ")[:19] if raw_ts else ""
        body = html.escape(entry.get("text", "")).replace("\n", "<br/>")

        col_note, col_del = st.columns([10, 1])
        with col_note:
            st.markdown(
                f"""
                <div class="note-bubble">
                    <small>🕐 {friendly_ts}</small>
                    <div class="note-body">{body}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with col_del:
            st.markdown("<br/><br/>", unsafe_allow_html=True)
            if st.button("🗑️", key=f"del_{i}_{raw_ts}", help="Delete this note"):
                delete_entry(i)
                st.rerun()

st.caption("Your notes are saved only on this device (up to 400 entries). Back them up if they matter to you.")