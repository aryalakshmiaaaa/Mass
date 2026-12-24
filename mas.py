import json
import random
from datetime import datetime
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Merry Christmas, Nichu!",
    page_icon="🎄",
    layout="wide",
)

# ---------------- Session State ----------------
if "active_surprise" not in st.session_state:
    st.session_state.active_surprise = None
if "opened_surprises" not in st.session_state:
    st.session_state.opened_surprises = set()
if "cookie_msg" not in st.session_state:
    st.session_state.cookie_msg = None
if "slot_reason" not in st.session_state:
    st.session_state.slot_reason = None
if "slot_hype" not in st.session_state:
    st.session_state.slot_hype = None

# ---------------- Christmas + Romantic Colorful CSS ----------------
st.markdown(
    """
    <style>
        /* Warm romantic cranberry, blush & pine gradient background */
        .stApp {
            background: linear-gradient(135deg, #fff0f3 0%, #ffe8ec 32%, #fff6e8 68%, #e9f5ee 100%);
            color: #7a1c38;
        }
        .block-container {
            max-width: 980px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }
        /* Override default dark Streamlit text with warm romantic colors */
        h1, h2, h3, h4 {
            color: #9b1c3c !important;
        }
        p, li, label, .stMarkdown, .stRadio label, .stMultiSelect label, .stSelectbox label {
            color: #6d233c !important;
        }
        div[data-testid="stMetricValue"] {
            color: #b91c3c !important;
            font-weight: 800;
        }
        div[data-testid="stMetricLabel"] p {
            color: #166534 !important;
            font-weight: 700;
        }
        /* Colorful Buttons */
        div.stButton > button {
            background: linear-gradient(90deg, #b91c3c 0%, #e11d48 50%, #f43f5e 100%) !important;
            color: #fffaf5 !important;
            border: none !important;
            border-radius: 999px !important;
            font-weight: 700 !important;
            padding: 0.55rem 1.2rem !important;
            box-shadow: 0 6px 18px rgba(185, 28, 60, 0.28) !important;
            transition: transform 0.15s ease, box-shadow 0.15s ease !important;
        }
        div.stButton > button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 10px 24px rgba(185, 28, 60, 0.38) !important;
            background: linear-gradient(90deg, #166534 0%, #15803d 55%, #d97706 100%) !important;
        }
        div.stButton > button p {
            color: #fffaf5 !important;
        }
        .hero-box {
            text-align: center;
            padding: 1.3rem 1rem 0.9rem 1rem;
        }
        .hero-title {
            font-family: Georgia, "Times New Roman", serif;
            font-size: clamp(2.2rem, 4.2vw, 3.2rem);
            font-weight: 800;
            background: linear-gradient(90deg, #9b1c3c 0%, #d9466a 45%, #166534 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 0.2rem 0 0.45rem 0;
            letter-spacing: -0.02em;
        }
        .hero-sub {
            color: #9b2c4e !important;
            font-size: 1.05rem;
            font-weight: 500;
            max-width: 560px;
            margin: 0 auto 1.25rem auto;
        }
        .card-shell {
            border-radius: 20px;
            padding: 1.2rem 1.25rem 1rem 1.25rem;
            border: 2px solid rgba(185, 28, 60, 0.16);
            box-shadow: 0 12px 28px rgba(155, 28, 60, 0.10);
            min-height: 178px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            margin-bottom: 0.55rem;
        }
        .card-light-red {
            background: linear-gradient(135deg, #ffe4ea 0%, #fecdd3 100%);
        }
        .card-light-gold {
            background: linear-gradient(135deg, #fef9c3 0%, #fde68a 100%);
            border-color: rgba(180, 83, 9, 0.22);
        }
        .card-light-pine {
            background: linear-gradient(135deg, #dcfce7 0%, #bbf7d0 100%);
            border-color: rgba(22, 101, 52, 0.22);
        }
        .card-top {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 0.65rem;
        }
        .pill {
            display: inline-block;
            font-size: 0.72rem;
            font-weight: 700;
            padding: 0.2rem 0.6rem;
            border-radius: 999px;
            background: rgba(190, 24, 93, 0.14);
            color: #9d174d;
        }
        .card-light-pine .pill {
            background: rgba(22, 101, 52, 0.15);
            color: #166534;
        }
        .card-light-gold .pill {
            background: rgba(180, 83, 9, 0.16);
            color: #92400e;
        }
        .card-num {
            font-size: 0.8rem;
            color: #be123c;
            font-weight: 700;
        }
        .card-title {
            font-family: Georgia, serif;
            font-size: 1.18rem;
            font-weight: 800;
            color: #881337;
            margin: 0.2rem 0 0.25rem 0;
        }
        .card-light-pine .card-title {
            color: #14532d;
        }
        .card-light-gold .card-title {
            color: #92400e;
        }
        .card-desc {
            font-size: 0.9rem;
            color: #9f1239 !important;
            margin: 0;
        }
        .card-light-pine .card-desc {
            color: #166534 !important;
        }
        .card-light-gold .card-desc {
            color: #b45309 !important;
        }
        .panel-box {
            background: linear-gradient(180deg, #fffafb 0%, #fff4f6 100%);
            border: 2px solid rgba(190, 24, 93, 0.18);
            border-radius: 22px;
            padding: 1.85rem;
            box-shadow: 0 14px 34px rgba(155, 28, 60, 0.10);
        }
        .score-banner {
            background: linear-gradient(135deg, #ffe4e6 0%, #fef3c7 60%, #dcfce7 100%);
            border: 2px solid rgba(190, 24, 93, 0.25);
            border-radius: 18px;
            padding: 1.3rem 1.5rem;
            margin-top: 1rem;
        }
        .reason-card {
            background: linear-gradient(135deg, #ffe4e6 0%, #fef3c7 100%);
            border: 2px solid #fb7185;
            border-radius: 20px;
            padding: 1.5rem;
            text-align: center;
            margin: 1rem 0;
        }
        .cookie-card {
            background: linear-gradient(135deg, #fef9c3 0%, #ffe4e6 100%);
            border: 2px dashed #e11d48;
            border-radius: 18px;
            padding: 1.35rem 1.5rem;
            text-align: center;
            margin-top: 1rem;
        }
        .footer-note {
            text-align: center;
            color: #be123c !important;
            font-weight: 600;
            font-size: 0.9rem;
            margin-top: 2.2rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------- Content Data ----------------
SURPRISES = [
    {
        "id": "countdown",
        "num": "01",
        "tag": "Live timer",
        "icon": "⏳",
        "title": "Love Countdown",
        "desc": "Every moment since & until Oct 27",
        "style": "card-light-red",
    },
    {
        "id": "cookie",
        "num": "02",
        "tag": "Interactive",
        "icon": "🥠",
        "title": "Funny Fortune Cookie",
        "desc": "Crack one open for chaos & romance",
        "style": "card-light-gold",
    },
    {
        "id": "quiz",
        "num": "03",
        "tag": "Quiz",
        "icon": "❄️",
        "title": "How Well Do You Know Me?",
        "desc": "My answers will surprise you",
        "style": "card-light-pine",
    },
    {
        "id": "date",
        "num": "04",
        "tag": "10 Date Ideas",
        "icon": "🌹",
        "title": "Build-A-Date",
        "desc": "Plan our next cozy, casual hangout",
        "style": "card-light-red",
    },
    {
        "id": "reasons",
        "num": "05",
        "tag": "Slot machine",
        "icon": "🎰",
        "title": "Reasons I Adore You",
        "desc": "Spin for love, laughs & hype",
        "style": "card-light-gold",
    },
    {
        "id": "letter",
        "num": "06",
        "tag": "Love Letter",
        "icon": "💌",
        "title": "Special Christmas Letter",
        "desc": "Read me while it snows ❄️",
        "style": "card-light-pine",
    },
]

CHRISTMAS_LETTER = """Merry Christmas to my favorite human who lives way too far away for my liking 😡😡😡! it's officially Christmas and you are NOT here to be my personal heater and I am actually so offended 💔💔 Like what do you mean you're in a whole different zip code??? This is so illegal I did not sign up for long distance I signed up for unlimited cuddles and kisses 🙄🙄 I hope Santa is real because I asked him for one thing teleportation or at least to deliver you wrapped in a bow hehhe if you get kidnapped by a man in red with reindeer, that's me, you're welcome. I tried to be specific like my bf handsome kinda dumb but in a hot way my property so hopefully he gets the right one 😋 Everyone is watching Christmas movies and kissing under mistletoes and I'm here kissing my pillow and pretending it's you 💔💔 Like imagine if we could just be all smoochy and christmassy together matching pajamasss watching movies together!!
Thank you for being my favorite notification listening to my dumb ahh things my 3amm we literally only have to beat the final boss which is long distance i believe in us 😼😼I love you more than cookies, more than free wifi, more than my sleep schedule which is saying a LOT
Merry Christmas my honey glazed donut cream bunnnyyy yumyum handsome boy"""

SINGLE_CHOICE_QUESTIONS = [
    {
        "question": "1. Who do I like more?",
        "options": ["Batman", "Joker", "You"],
        "answer": "You",
    },
    {
        "question": "2. What's my favourite?",
        "options": ["Cat", "Dog", "Catboy nichu", "None of the ABOVE"],
        "answer": "Catboy nichu",
    },
    {
        "question": "3. How many kids are we having?",
        "options": ["0", "6-7", "Football team", "Zillion", "None of the ABOVE"],
        "answer": "Zillion",
    },
    {
        "question": "4. Who is always right in an argument?",
        "options": ["Me", "Also me", "You when you agree with me", "None of the ABOVE"],
        "answer": "Me",
    },
    {
        "question": "5. What's my favourite word?",
        "options": ["Kundi", "Nichu", "Food", "None of the ABOVE"],
        "answer": "Nichu",
    },
    {
        "question": "6. What is the real reason you're dating me?",
        "options": [
            "My dazzling personality and charm",
            "You're too deep in now to start over with someone else",
            "Free entertainment",
            "None of the ABOVE",
        ],
        "answer": "My dazzling personality and charm",
    },
]

Q7_OPTIONS = [
    "Nothing, it's just for fun",
    "You owe me a treat next time we see each other",
    "You have to write a 500 word essay on why I'm awesome",
    "None of the ABOVE",
]
Q7_CORRECT = {
    "You owe me a treat next time we see each other",
    "You have to write a 500 word essay on why I'm awesome",
}

FORTUNES = [
    "Warning: You are dangerously close to being hugged until you forget your own name.",
    "Santa checked the list twice—turns out you're naughty AND my favorite person. Win-win.",
    "A future date involves overpriced coffee, shared fries, and me stealing your hoodie.",
    "Your lucky numbers today: 27, 10, and however many kisses you owe me.",
    "You will soon receive an unreasonably long rant followed immediately by 'love you tho'.",
    "Plot twist: Batman is jealous because you're officially the main character in my life.",
    "Outlook: 100% chance of smiling at your phone like an idiot later tonight.",
    "You are legally obligated to send a cute selfie after cracking this cookie. I don't make the rules.",
    "Breaking news: Long distance just filed a complaint because we're still winning.",
    "Your soulmate is thinking about you right now (spoiler alert: it's me).",
    "Good vibes, cozy blankets, and zero personal space are heading your way.",
    "Even if we were stranded on a desert island, I'd still let you have the last bite… maybe.",
    "You've unlocked: One (1) free pass to pick the next movie. Use it wisely, Catboy Nichu.",
    "Reminder: You're hotter than fresh hot cocoa and twice as comforting.",
    "The universe says: stop being cute from miles away, it's distracting.",
    "Your fortune: Forever stuck with me, my mood swings, and my double texts. Good luck!",
]

CASUAL_DATE_IDEAS = [
    "Late-night drive with our shared playlist & windows slightly down",
    "Thrift shopping challenge (pick a funny/cute outfit for each other)",
    "Cozy café hop — try two spots and rate their iced coffee & desserts",
    "Sunset picnic with snacks, fairy lights, and zero phone scrolling",
    "Cook a brand-new recipe together (bonus points if we make a mess)",
    "Arcade or bowling night — loser buys ice cream",
    "Bookstore browse where we each pick a book for the other",
    "Pillow fort movie marathon with forehead kisses & way too many snacks",
    "Evening street-food crawl and people-watching walk",
    "Paint-and-sip (or doodle each other terribly) while listening to music",
]

DATE_SNACKS = [
    "Iced coffee / cold brew",
    "Spicy noodles & momos",
    "Loaded fries (we're sharing)",
    "Ice cream / sundaes",
    "Warm brownies or cookies",
    "Masala chai & snacks",
    "Pizza in bed",
]

RAW_REASONS = [
    "You make long distance feel easy",
    "You're my favorite notification ever",
    "You listen to my 3am rants like it's your job",
    "You hype me up even from miles away",
    "You're handsome kinda dumb but in a hot way",
    "You make me feel so safe and loved",
    "You put up with my mood swings like a pro",
    "You're literally my personal heater in my head",
    "You make me believe we can beat this LDR boss",
    "You're my biggest supporter",
    "You make me laugh when I'm about to crash out",
    "Patient with me",
    "You make boring days feel cozy",
    "I can be my weirdest self with you",
    "You make me excited for our future",
    "You're my favorite distraction",
    "You text me like you actually want to talk to me",
    "You make me feel pretty without even trying",
    "You never let distance be an excuse",
    "You make me want to be less of a menace (a little)",
    "You make my heart do dumb fluttery things",
    "You're my person, even from far away",
    "You love me the way I need to be loved",
    "Because it's YOU. Always you.",
    "You make me feel chosen every day",
    "You turn my bad days into soft days",
    "You actually listen, not just reply",
    "You make waiting feel worth it",
    "You make me giggle like an idiot",
    "You never get tired of my double texts",
    "You match my weird energy perfectly",
    "You make me feel hot even in my ugliest fit",
    "You make distance look less scary",
    "You give the best pep talks",
    "You make me feel calm when I'm spiraling",
    "You believe in us",
    "You make me excited to wake up",
    "You let me steal all your time",
    "You make me feel like home is a person",
    "You make my heart feel so full",
    "You make me want to be better",
    "You make me feel seen, fr",
    "You make me laugh through tears",
    "You make future plans feel real",
    "You make me feel lucky af",
    "You make me miss someone in a good way",
    "You make my playlists better",
    "You make me feel like I'm winning at love",
    "You make every countdown worth it",
    "You make me love loving you",
    "You make me feel adored from miles away",
    "You always text back like you mean it",
    "You make my heart do backflips",
    "You make me feel less alone",
    "You never make me doubt us",
    "You make waiting feel romantic not sad",
    "You make me feel soft and safe",
    "You make me excited",
    "You make me forget the distance sometimes",
    "You make my bad mood go poof",
    "You make me feel understood",
    "You make me want to spam you with love",
    "You make me believe in soulmates",
    "You make me feel like we're a team",
    "You make me smile at my phone like an idiot",
    "You make me feel cherished",
    "You make long texts worth writing",
    "You make me feel like I'm enough",
    "You make me love the future",
    "You make my heart feel light",
    "You make me feel like you choose me daily",
    "You make me giggle",
    "You make me feel spoiled with attention",
    "You make my day better with one text",
    "You make me feel like distance is temporary",
    "You make me want to be your wife era",
    "You make me feel like I'm home",
    "You make me laugh when I wanna cry",
    "You make me feel like I'm winning",
    "You make my love language feel seen",
    "You make me obsessed in a healthy way",
    "You make me proud to call you mine",
    "You make loving you the easiest thing ever",
]

REASONS = [(i + 1, text) for i, text in enumerate(RAW_REASONS)]

HYPE_BADGES = [
    "🔥 JACKPOT! 1000/10 certified",
    "💖 Soft & romantic pull",
    "😂 True story, zero lies detected",
    "🎄 Santa approved this one",
    "✨ Frame this and put it on the fridge",
    "💌 Instant heart-flutter unlocked",
]

# ---------------- Helpers ----------------
def open_surprise(surprise_id: str):
    st.session_state.active_surprise = surprise_id
    st.session_state.opened_surprises.add(surprise_id)

def go_home():
    st.session_state.active_surprise = None

def get_score_title(score: int) -> tuple[str, str]:
    if score == 7:
        return (
            "👑 Supreme Nichu Whisperer",
            "Unbelievable. You read my mind like holiday fairy lights—treat earned, zero essays required.",
        )
    if score >= 5:
        return (
            "🎄 Certified Main-Character Partner",
            "Very impressive! You still owe a tiny festive bribe for the ones you missed, though.",
        )
    if score >= 3:
        return (
            "🦌 Cozy Chaos Apprentice",
            "Halfway there! Start drafting that 500-word essay or picking out snacks.",
        )
    return (
        "🪨 Coal-Powered Rookie",
        "Oh no, Nichu… both the treat AND the 500-word essay are officially on probation.",
    )

def render_typewriter_letter(message: str):
    safe_msg = json.dumps(message)
    html_code = f"""
    <!DOCTYPE html>
    <html>
    <head>
      <style>
        html, body {{
          margin: 0;
          padding: 0;
          background: transparent;
          font-family: Georgia, "Times New Roman", serif;
        }}
        .letter-stage {{
          position: relative;
          overflow: hidden;
          border-radius: 22px;
          background: linear-gradient(145deg, #fff5f7 0%, #fffbeb 50%, #ecfdf5 100%);
          border: 2px solid #f43f5e;
          padding: 2rem 1.8rem 1.6rem 1.8rem;
          min-height: 430px;
          box-shadow: 0 12px 30px rgba(155, 28, 60, 0.14);
        }}
        .snowflake {{
          position: absolute;
          top: -20px;
          color: #ffffff;
          text-shadow: 0 0 6px rgba(190, 24, 93, 0.35);
          user-select: none;
          pointer-events: none;
          animation: fall linear infinite;
          z-index: 1;
        }}
        @keyframes fall {{
          to {{
            transform: translateY(560px) rotate(360deg);
          }}
        }}
        .letter-content {{
          position: relative;
          z-index: 2;
        }}
        .letter-header {{
          display: flex;
          justify-content: space-between;
          align-items: center;
          margin-bottom: 1rem;
          flex-wrap: wrap;
          gap: 0.5rem;
        }}
        .letter-title {{
          font-size: 1.35rem;
          font-weight: 800;
          color: #9b1c3c;
          margin: 0;
        }}
        .letter-badge {{
          background: rgba(22, 101, 52, 0.14);
          color: #166534;
          font-family: system-ui, sans-serif;
          font-size: 0.78rem;
          font-weight: 700;
          padding: 0.25rem 0.7rem;
          border-radius: 999px;
        }}
        #typed-text {{
          font-size: 1.07rem;
          line-height: 1.78;
          color: #7a1c38;
          white-space: pre-wrap;
          margin: 0;
        }}
        .cursor {{
          display: inline-block;
          width: 3px;
          height: 1.15em;
          background: #e11d48;
          margin-left: 2px;
          vertical-align: text-bottom;
          animation: blink 0.8s step-end infinite;
        }}
        @keyframes blink {{
          50% {{ opacity: 0; }}
        }}
        .controls {{
          margin-top: 1.25rem;
          display: flex;
          gap: 0.6rem;
          flex-wrap: wrap;
        }}
        .btn {{
          font-family: system-ui, sans-serif;
          font-size: 0.85rem;
          font-weight: 700;
          border: none;
          border-radius: 999px;
          padding: 0.45rem 1rem;
          cursor: pointer;
          color: #fffaf5;
          background: linear-gradient(90deg, #b91c3c, #e11d48);
          box-shadow: 0 4px 12px rgba(185, 28, 60, 0.25);
        }}
        .btn.pine {{
          background: linear-gradient(90deg, #166534, #15803d);
          box-shadow: 0 4px 12px rgba(22, 101, 52, 0.25);
        }}
      </style>
    </head>
    <body>
      <div class="letter-stage" id="stage">
        <div class="letter-content">
          <div class="letter-header">
            <h3 class="letter-title">💌 For My Handsome Boy, Nichu</h3>
            <span class="letter-badge">❄️ Special Christmas Letter</span>
          </div>
          <p id="typed-text"></p><span class="cursor" id="cursor"></span>
          <div class="controls">
            <button class="btn" onclick="skipTyping()">Show Full Letter ✨</button>
            <button class="btn pine" onclick="startTyping()">Replay Typewriter 🔄</button>
          </div>
        </div>
      </div>

      <script>
        const message = {safe_msg};
        const textEl = document.getElementById("typed-text");
        const cursorEl = document.getElementById("cursor");
        let idx = 0;
        let timer = null;

        function typeStep() {{
          if (idx < message.length) {{
            textEl.textContent += message.charAt(idx);
            idx++;
            const ch = message.charAt(idx - 1);
            const delay = (ch === "." || ch === "!" || ch === "?" || ch === "\\n") ? 110 : 28;
            timer = setTimeout(typeStep, delay);
          }} else {{
            cursorEl.style.display = "none";
          }}
        }}

        function startTyping() {{
          clearTimeout(timer);
          textEl.textContent = "";
          cursorEl.style.display = "inline-block";
          idx = 0;
          typeStep();
        }}

        function skipTyping() {{
          clearTimeout(timer);
          textEl.textContent = message;
          cursorEl.style.display = "none";
        }}

        // Gentle falling snowflakes inside the letter card
        const stage = document.getElementById("stage");
        const flakes = ["❄", "❅", "❆", "•"];
        for (let i = 0; i < 28; i++) {{
          const flake = document.createElement("span");
          flake.className = "snowflake";
          flake.textContent = flakes[i % flakes.length];
          flake.style.left = Math.random() * 100 + "%";
          flake.style.fontSize = (10 + Math.random() * 14) + "px";
          flake.style.opacity = (0.45 + Math.random() * 0.5).toFixed(2);
          flake.style.animationDuration = (4.5 + Math.random() * 6).toFixed(2) + "s";
          flake.style.animationDelay = (Math.random() * 5).toFixed(2) + "s";
          stage.appendChild(flake);
        }}

        startTyping();
      </script>
    </body>
    </html>
    """
    components.html(html_code, height=560, scrolling=True)

# ---------------- Detail Views ----------------
def render_detail(surprise_id: str):
    if st.button("← Back to all surprises", key="back_btn"):
        go_home()
        st.rerun()

    st.markdown('<div class="panel-box">', unsafe_allow_html=True)

    if surprise_id == "countdown":
        st.subheader("⏳ Love Countdown — October 27")
        now = datetime.now()

        next_oct27 = datetime(now.year, 10, 27, 0, 0, 0)
        if now >= next_oct27:
            next_oct27 = datetime(now.year + 1, 10, 27, 0, 0, 0)
        diff_until = next_oct27 - now
        d_until = diff_until.days
        h_until, rem = divmod(diff_until.seconds, 3600)
        m_until, _ = divmod(rem, 60)

        last_oct27 = datetime(now.year, 10, 27, 0, 0, 0)
        if now < last_oct27:
            last_oct27 = datetime(now.year - 1, 10, 27, 0, 0, 0)
        days_since = (now - last_oct27).days

        st.markdown("**Countdown to our next October 27:**")
        c1, c2, c3 = st.columns(3)
        c1.metric("Days", d_until)
        c2.metric("Hours", h_until)
        c3.metric("Minutes", m_until)

        st.markdown("---")
        st.metric("Days since our last October 27", f"{days_since} days ❤️")
        st.caption("Refresh the page to update the live countdown.")

    elif surprise_id == "cookie":
        st.subheader("🥠 Funny & Romantic Fortune Cookie")
        st.write("Tap below to crack open a chaotic-cute fortune for Nichu.")
        if st.button("Crack Open a Cookie ✨", type="primary"):
            st.session_state.cookie_msg = random.choice(FORTUNES)
            st.snow()
        if st.session_state.cookie_msg:
            st.markdown(
                f"""
                <div class="cookie-card">
                    <div style="font-size:1.5rem;">🥠💖🎄</div>
                    <h3 style="color:#9b1c3c; margin:0.4rem 0;">“{st.session_state.cookie_msg}”</h3>
                </div>
                """,
                unsafe_allow_html=True,
            )

    elif surprise_id == "quiz":
        st.subheader("❄️ How Well Do You Know Me?")
        answers = []
        for idx, q in enumerate(SINGLE_CHOICE_QUESTIONS):
            choice = st.radio(
                q["question"],
                q["options"],
                index=None,
                key=f"quiz_q_{idx}",
            )
            answers.append(choice)
            st.write("")

        q7_selection = st.multiselect(
            "7. What happens if you lose this quiz? (Pick all the right penalties!)",
            Q7_OPTIONS,
            key="quiz_q_6",
        )

        if st.button("Check My Answers", type="primary"):
            if None in answers or not q7_selection:
                st.warning("Answer every question (including #7) first, Nichu! 😄")
            else:
                score = sum(
                    1 for ans, q in zip(answers, SINGLE_CHOICE_QUESTIONS) if ans == q["answer"]
                )
                if set(q7_selection) == Q7_CORRECT:
                    score += 1

                title, subtitle = get_score_title(score)
                if score == 7:
                    st.balloons()

                st.markdown(
                    f"""
                    <div class="score-banner">
                        <div style="font-size:0.88rem; font-weight:800; color:#be123c;">
                            SCORE: {score} / 7
                        </div>
                        <h3 style="margin:0.25rem 0; color:#166534;">{title}</h3>
                        <p style="margin:0; color:#881337;">{subtitle}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    elif surprise_id == "date":
        st.subheader("🌹 Build-A-Date (10 Casual & Romantic Ideas)")
        date_idea = st.selectbox("Pick our vibe", CASUAL_DATE_IDEAS)
        snacks = st.multiselect(
            "Snacks & Drinks",
            DATE_SNACKS,
            default=["Iced coffee / cold brew", "Loaded fries (we're sharing)"],
        )
        energy = st.radio(
            "Extra Spice Level",
            ["Extra cuddly & soft", "Chaotic & giggly", "Deep 3am-style talks"],
        )
        col_a, col_b = st.columns(2)
        with col_a:
            lock_in = st.button("Lock In Our Date 💖", type="primary", use_container_width=True)
        with col_b:
            surprise_me = st.button("Pick One For Us 🎲", use_container_width=True)

        if surprise_me:
            pick = random.choice(CASUAL_DATE_IDEAS)
            snack_pick = random.sample(DATE_SNACKS, 2)
            st.balloons()
            st.success(f"**Fate chose:** {pick} + {', '.join(snack_pick)}!")
        elif lock_in:
            st.balloons()
            st.success(
                f"**Nichu's Date Plan:** {date_idea} + {', '.join(snacks) if snacks else 'just us'} — Vibe: *{energy}*."
            )

    elif surprise_id == "reasons":
        st.subheader("🎰 Reasons I Adore You")
        if st.button("Pull the Lever 🎲💖", type="primary"):
            st.session_state.slot_reason = random.choice(REASONS)
            st.session_state.slot_hype = random.choice(HYPE_BADGES)
            st.snow()
        num, reason = st.session_state.slot_reason or REASONS[0]
        hype = st.session_state.slot_hype or HYPE_BADGES[0]

        st.markdown(
            f"""
            <div class="reason-card">
                <div style="font-size:0.85rem; font-weight:800; color:#166534; margin-bottom:0.35rem;">
                    {hype}
                </div>
                <h2 style="color:#9b1c3c; margin:0.2rem 0;">#{num} — “{reason}”</h2>
            </div>
            """,
            unsafe_allow_html=True,
        )

        with st.expander(f"Read all {len(REASONS)} reasons"):
            for r_num, r_text in REASONS:
                st.markdown(f"- **{r_num}.** {r_text}")

    elif surprise_id == "letter":
        st.subheader("💌 Special Christmas Letter")
        st.snow()
        render_typewriter_letter(CHRISTMAS_LETTER)

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Main App ----------------
if st.session_state.active_surprise:
    render_detail(st.session_state.active_surprise)
else:
    opened_count = len(st.session_state.opened_surprises)
    total_count = len(SURPRISES)
    st.markdown(
        f"""
        <div class="hero-box">
            <div style="font-size:1.85rem;">🎄💖✨</div>
            <h1 class="hero-title">Merry Christmas, Nichu!</h1>
            <p class="hero-sub">
                I built this whole cozy little world just for you. Six romantic & festive surprises inside —
                open them one by one. ❄️ ({opened_count}/{total_count} opened)
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    for row_start in range(0, len(SURPRISES), 3):
        cols = st.columns(3, gap="medium")
        for idx, item in enumerate(SURPRISES[row_start : row_start + 3]):
            with cols[idx]:
                opened_badge = " · Opened ✓" if item["id"] in st.session_state.opened_surprises else ""
                st.markdown(
                    f"""
                    <div class="card-shell {item['style']}">
                        <div>
                            <div class="card-top">
                                <span class="pill">{item['tag']}</span>
                                <span class="card-num">{item['num']}{opened_badge}</span>
                            </div>
                            <div style="font-size:1.4rem;">{item['icon']}</div>
                            <div class="card-title">{item['title']}</div>
                            <p class="card-desc">{item['desc']}</p>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button("Open →", key=f"open_{item['id']}", use_container_width=True):
                    open_surprise(item["id"])
                    st.rerun()

    st.markdown(
        '<div class="footer-note">Made with 🎄 & way too much love, just for Nichu</div>',
        unsafe_allow_html=True,
    )