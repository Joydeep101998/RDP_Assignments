
import streamlit as st

st.set_page_config(
    page_title="Charly - Character Studio",
    page_icon="🔮",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: #0B1020;
    color: #F8FAFC;
}

.block-container {
    padding-top: 2rem;
    max-width: 1150px;
}

.hero {
    background: linear-gradient(120deg, #171D38, #252052);
    padding: 35px;
    border-radius: 22px;
    border: 1px solid #39366B;
    margin-bottom: 30px;
}

.hero h1 {
    font-size: 42px;
    color: #FFFFFF;
    margin-bottom: 5px;
}

.hero p {
    color: #A5B4FC;
    font-size: 16px;
}

.section-title {
    color: #C4B5FD;
    font-size: 20px;
    font-weight: 600;
    margin-bottom: 12px;
}

div[data-testid="stTextArea"] textarea,
div[data-testid="stTextInput"] input {
    background: #171D33;
    color: white;
    border: 1px solid #393F63;
    border-radius: 12px;
}

div[data-testid="stTextArea"] textarea:focus,
div[data-testid="stTextInput"] input:focus {
    border: 1px solid #A78BFA;
    box-shadow: 0 0 8px #8B5CF6;
}

div.stButton > button {
    background: linear-gradient(90deg, #7C3AED, #2563EB);
    color: white;
    border: none;
    border-radius: 12px;
    height: 48px;
    font-size: 16px;
    font-weight: 600;
}

div.stButton > button:hover {
    border: 1px solid #A78BFA;
    color: white;
}

.stat-card {
    background: linear-gradient(145deg, #1B2340, #171D33);
    border: 1px solid #343B61;
    padding: 22px;
    border-radius: 17px;
    text-align: center;
    min-height: 125px;
}

.stat-label {
    color: #A5B4FC;
    font-size: 14px;
}

.stat-value {
    color: #FFFFFF;
    font-size: 32px;
    font-weight: bold;
    margin-top: 8px;
}

.result-card {
    background: linear-gradient(120deg, #31245C, #173B60);
    border: 1px solid #6552A6;
    border-radius: 18px;
    padding: 25px;
    text-align: center;
}

.result-number {
    font-size: 65px;
    font-weight: bold;
    color: #67E8F9;
}

.result-text {
    color: #E0E7FF;
    font-size: 17px;
}

.footer {
    text-align: center;
    color: #64748B;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>🔮 CHARLY.</h1>
    <p>Your smart character analysis studio.
    Count, explore and understand your text.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- INPUT SECTION ----------------

left, right = st.columns([1.6, 1])

with left:

    st.markdown(
        '<div class="section-title">✍️ Your Text Workspace</div>',
        unsafe_allow_html=True
    )

    sentence = st.text_area(
        "Enter your text",
        placeholder="Start typing something amazing...",
        height=220,
        label_visibility="collapsed"
    )

with right:

    st.markdown(
        '<div class="section-title">🎯 Character Selector</div>',
        unsafe_allow_html=True
    )

    specific_character = st.text_input(
        "Enter a character",
        placeholder="e.g. a",
        max_chars=1
    )

    st.markdown("### 💡 Quick Tips")
    st.info("• Enter any single character.\n\n• Spaces and symbols are supported.\n\n• Counting is case-sensitive.")

    count_button = st.button(
        "⚡ Analyse My Text",
        use_container_width=True
    )


# ---------------- LIVE STATISTICS ----------------

total_characters = len(sentence)
total_words = len(sentence.split())
total_spaces = sentence.count(" ")

st.markdown("---")
st.markdown("### 📊 Live Text Statistics")

c1, c2, c3 = st.columns(3)

stats = [
    (c1, "TOTAL CHARACTERS", total_characters),
    (c2, "TOTAL WORDS", total_words),
    (c3, "TOTAL SPACES", total_spaces)
]

for col, label, value in stats:
    with col:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">{label}</div>
            <div class="stat-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)


# ---------------- ANALYSIS SECTION ----------------

if count_button:

    if not sentence.strip():
        st.warning("Please enter some text first!")

    elif not specific_character:
        st.warning("Please select a character!")

    else:

        count = sentence.count(specific_character)
        percentage = (count / total_characters) * 100

        st.markdown("---")
        st.markdown("### ✨ Analysis Result")

        r1, r2 = st.columns([1, 1.5])

        with r1:
            st.markdown(f"""
            <div class="result-card">
                <div class="result-text">
                    Occurrences of '{specific_character}'
                </div>
                <div class="result-number">{count}</div>
                <div class="result-text">
                    Times Found 🎯
                </div>
            </div>
            """, unsafe_allow_html=True)

        with r2:

            st.markdown("#### 📈 Character Frequency")

            st.metric(
                "Frequency Percentage",
                f"{percentage:.2f}%"
            )

            st.progress(count / total_characters)

            if count == 0:
                st.warning("Character not found in your text.")
            else:
                st.success(
                    f"'{specific_character}' appears {count} times!"
                )

        if count > 0:
            st.balloons()


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    Made with 💜 using Python & Streamlit
    <br>
    © 2026 CHARLY. Character Analysis Studio
</div>
""", unsafe_allow_html=True)
