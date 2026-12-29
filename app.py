import html
import random
import string
import time

import streamlit as st

from password_generator import ALL_CHARS, MAX_LENGTH, MIN_LENGTH, generate_password

st.set_page_config(page_title="Password Generator", page_icon="🔐")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@600&family=Sora:wght@400;700&display=swap');
.stApp {background:linear-gradient(135deg,#071a2b,#0d3440,#1b1f4a); background-size:300% 300%;
        animation:drift 16s ease infinite; color:#eaf6f6;}
.stApp h1, .stApp p, .stApp label {font-family:'Sora',sans-serif; color:#eaf6f6;}
.stApp .stButton button {background:#3ce0c5; border:2px solid #3ce0c5; color:#071a2b;}
.stApp .stButton button:hover, .stApp .stButton button:active {background:#ffd166; border-color:#ffd166; color:#071a2b;}
.stApp .stButton button:focus-visible {outline:3px solid #fff; outline-offset:2px; color:#071a2b;}
.stApp .stButton button p {color:#071a2b; font-weight:700;}
header[data-testid="stHeader"] {background:transparent;}
.lock {font-size:4rem; text-align:center; animation:float 3s ease-in-out infinite;}
.vault {font:600 1.6rem 'JetBrains Mono',monospace; text-align:center; word-break:break-all;
        padding:1.4rem; margin:.5rem 0; border:2px solid #3ce0c5; border-radius:14px;
        background:#04101c; animation:glow 2.4s ease-in-out infinite;}
.u{color:#ffd166}.l{color:#eaf6f6}.d{color:#3ce0c5}.s{color:#ff7aa2}
@keyframes drift {0%,100%{background-position:0% 50%} 50%{background-position:100% 50%}}
@keyframes float {50%{transform:translateY(-10px)}}
@keyframes glow {50%{box-shadow:0 0 24px #3ce0c5aa}}
@media (prefers-reduced-motion:reduce) {*{animation:none !important}}
</style>
""", unsafe_allow_html=True)


def show(box, text):
    """Draw text in the vault, coloured by character type."""
    spans = ""
    for ch in text:
        if ch in string.ascii_uppercase:
            kind = "u"
        elif ch in string.ascii_lowercase:
            kind = "l"
        elif ch in string.digits:
            kind = "d"
        else:
            kind = "s"
        # Numeric entity stops Markdown/HTML from interpreting symbols
        spans += f'<span class="{kind}">&#{ord(ch)};</span>'
    box.markdown(f'<div class="vault">{spans}</div>', unsafe_allow_html=True)


def reveal(box, password):
    """Animation: random characters lock into place from left to right."""
    frames = 24
    for frame in range(frames):
        done = len(password) * frame // frames
        noise = "".join(random.choice(ALL_CHARS) for _ in password[done:])
        show(box, password[:done] + noise)
        time.sleep(0.04)
    show(box, password)


st.markdown('<div class="lock">🔐</div>', unsafe_allow_html=True)
st.title("Password Generator", anchor=False)

length = st.slider("Password length", MIN_LENGTH, MAX_LENGTH, 16)
clicked = st.button("Generate password", use_container_width=True)

if clicked:
    st.session_state.password = generate_password(length)

if "password" in st.session_state:
    password = st.session_state.password
    box = st.empty()
    if clicked:
        reveal(box, password)
    else:
        show(box, password)

    n = len(password)
    label, score = (("Weak", 0.25) if n < 8 else ("Fair", 0.5) if n < 12
                    else ("Strong", 0.8) if n < 16 else ("Very strong", 1.0))
    st.progress(score, text=f"{label} ({n} characters)")
    st.caption("Use the copy icon to copy your password.")
    st.code(password, language=None)
    if clicked and n >= 16:
        st.balloons()
