import streamlit as st
from eligibility import check_eligibility
from ai_assistant import ask_scheme_question

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Government Scheme Agent",
    page_icon="🏛️",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(
        135deg,
        #0f172a 0%,
        #1e3a8a 50%,
        #2563eb 100%
    );
}

/* Main container */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Title */
.title {
    text-align: center;
    color: white;
    font-size: 42px;
    font-weight: bold;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #dbeafe;
    font-size: 18px;
    margin-bottom: 30px;
}

/* Hero Section */
.hero-box {
    background: rgba(255,255,255,0.12);
    backdrop-filter: blur(12px);
    border-radius: 20px;
    padding: 25px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
    border: 1px solid rgba(255,255,255,0.15);
}

/* Input Container */
.input-box {
    background: rgba(255,255,255,0.12);
    backdrop-filter: blur(12px);
    border-radius: 20px;
    padding: 20px;
    border: 1px solid rgba(255,255,255,0.15);
    margin-bottom: 20px;
}

/* Scheme Cards */
.scheme-card {
    background: rgba(255,255,255,0.12);
    backdrop-filter: blur(12px);
    border-radius: 20px;
    padding: 20px;
    margin-top: 15px;
    margin-bottom: 15px;
    border: 1px solid rgba(255,255,255,0.15);
    color: white;
}

/* Buttons */
.stButton > button {
    width: 100%;
    height: 55px;
    border-radius: 12px;
    border: none;
    background: linear-gradient(
        90deg,
        #06b6d4,
        #3b82f6
    );
    color: white;
    font-size: 18px;
    font-weight: bold;
}

/* Labels */
label {
    color: white !important;
    font-weight: 600 !important;
}

/* Selectbox */
.stSelectbox div[data-baseweb="select"] {
    background-color: white !important;
    border-radius: 10px;
}

.stSelectbox div[data-baseweb="select"] * {
    color: black !important;
}

/* Selected dropdown value */
[data-baseweb="select"] span {
    color: black !important;
    font-weight: 600 !important;
}

/* Dropdown menu */
div[role="listbox"] {
    background-color: white !important;
}

div[role="option"] {
    color: black !important;
}

/* Number Input */
.stNumberInput input {
    background-color: white !important;
    color: black !important;
    border-radius: 10px;
}

/* Text Input */
.stTextInput input {
    background-color: white !important;
    color: black !important;
    border-radius: 10px;
}

/* Checkbox text */
.stCheckbox label {
    color: white !important;
}

/* Headers */
h1, h2, h3 {
    color: white !important;
}

/* General text */
p {
    color: white;
}
            /* AI Explanation Text */
.stMarkdown {
    color: #ffffff;
}

/* AI Response Container */
.ai-response {
    background: rgba(255,255,255,0.15);
    backdrop-filter: blur(10px);
    padding: 20px;
    border-radius: 15px;
    color: white !important;
    border: 1px solid rgba(255,255,255,0.2);
    margin-top: 10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<h1 class='title'>
🏛️ AI Government Scheme Eligibility Agent
</h1>

<p class='subtitle'>
Discover government schemes tailored to your profile using AI
</p>
""", unsafe_allow_html=True)

# ---------------- HERO SECTION ----------------
st.markdown("""
<div class='hero-box'>
<h2>🚀 Find Government Benefits Instantly</h2>

<p>
Check your eligibility, understand benefits,
and get AI-powered guidance for scholarships,
farmer schemes, employment support,
startup funding and much more.
</p>

</div>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "schemes" not in st.session_state:
    st.session_state.schemes = []

if "user" not in st.session_state:
    st.session_state.user = {}

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---------------- USER DETAILS ----------------
st.subheader("📋 Enter Your Details")

col1, col2 = st.columns(2)

with col1:

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=100,
        value=20
    )

    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    state = st.selectbox(
        "State",
        [
            "Karnataka",
            "Tamil Nadu",
            "Maharashtra",
            "Kerala",
            "Andhra Pradesh"
        ]
    )

with col2:

    income = st.number_input(
        "Annual Income (₹)",
        min_value=0,
        value=200000
    )

# ---------------- CATEGORY ----------------
st.subheader("🎯 Select Your Category")

c1, c2, c3 = st.columns(3)

with c1:
    student = st.checkbox("🎓 Student")
    farmer = st.checkbox("🌾 Farmer")
    employed = st.checkbox("💼 Employed")

with c2:
    self_employed = st.checkbox("🚀 Self Employed")
    unemployed = st.checkbox("📌 Unemployed")

with c3:
    bpl = st.checkbox("🏠 BPL")
    disabled = st.checkbox("♿ Disabled")

# ---------------- BUTTON ----------------
if st.button("🔍 Check Eligibility"):

    st.session_state.user = {
        "age": age,
        "gender": gender,
        "state": state,
        "income": income,
        "student": student,
        "farmer": farmer,
        "employed": employed,
        "self_employed": self_employed,
        "unemployed": unemployed,
        "bpl": bpl,
        "disabled": disabled
    }

    st.session_state.schemes = check_eligibility(
        st.session_state.user
    )

    st.session_state.chat_history = []

# ---------------- RESULTS ----------------
if st.session_state.schemes:

    st.success(
        f"🎉 Found {len(st.session_state.schemes)} Eligible Scheme(s)"
    )

    for scheme in st.session_state.schemes:

        st.markdown(
            f"""
            <div class="scheme-card">
                <h3>🏆 {scheme['name']}</h3>
                <p><b>Benefits:</b> {scheme.get('benefits','N/A')}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("📄 Required Documents")

        for doc in scheme.get("documents", []):
            st.write(f"✅ {doc}")

    # ---------------- AI CHATBOT ----------------

st.subheader("🤖 AI Scheme Assistant")

if len(st.session_state.schemes) > 0:

    scheme_names = [
        scheme["name"]
        for scheme in st.session_state.schemes
    ]

    selected_scheme_name = st.selectbox(
        "🎯 Select a Scheme",
        scheme_names
    )

    selected_scheme = next(
        (
            scheme
            for scheme in st.session_state.schemes
            if scheme["name"] == selected_scheme_name
        ),
        None
    )

else:

    st.warning("No eligible schemes found.")

# Show chat history
for msg in st.session_state.chat_history:

    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User question input
question = st.text_input(
    "💬 Ask anything about this scheme"
)

if question:

    # Save user message
    st.session_state.chat_history.append(
        {
            "role": "user",
            "content": question
        }
    )


    with st.chat_message("user"):
        st.write(question)

    try:

        with st.spinner("AI is thinking..."):

            answer = ask_scheme_question(
                st.session_state.user,
                selected_scheme,
                question,
                st.session_state.chat_history[:-1]
            )

        st.session_state.chat_history.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        with st.chat_message("assistant"):
            st.write(answer)

    except Exception as e:
        st.error(f"AI Error: {e}")
else:

    st.info(
        "👆 Enter your details and click 'Check Eligibility'"
    ) 