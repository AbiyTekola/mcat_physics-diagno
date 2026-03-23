import streamlit as st

# ----------------------------
# PAGE SETUP
# ----------------------------
st.set_page_config(
    page_title="MCAT Physics Logic Fixer",
    page_icon="🚀",
    layout="centered"
)

# ----------------------------
# CUSTOM CSS
# ----------------------------
st.markdown("""
<style>
    .main {
        padding-top: 1.5rem;
    }
    .hero-box {
        padding: 1.2rem 1.2rem 0.8rem 1.2rem;
        border-radius: 14px;
        background: linear-gradient(135deg, #0f172a, #111827);
        color: white;
        margin-bottom: 1rem;
        border: 1px solid rgba(255,255,255,0.08);
    }
    .topic-box {
        background-color: #16324f;
        padding: 0.8rem 1rem;
        border-radius: 12px;
        margin-top: 0.8rem;
        margin-bottom: 1.2rem;
        font-weight: 600;
        color: #7cc3ff;
    }
    .diagnosis-box {
        background-color: rgba(180, 40, 40, 0.15);
        border-left: 5px solid #ff6b6b;
        padding: 1rem;
        border-radius: 10px;
        margin-top: 1rem;
        margin-bottom: 1rem;
    }
    .nudge-box {
        background-color: rgba(150, 140, 30, 0.18);
        border-left: 5px solid #d4c548;
        padding: 1rem;
        border-radius: 10px;
        margin-top: 0.8rem;
        margin-bottom: 1rem;
    }
    .fix-box {
        background-color: rgba(40, 120, 80, 0.15);
        border-left: 5px solid #41c784;
        padding: 1rem;
        border-radius: 10px;
        margin-top: 0.8rem;
        margin-bottom: 1rem;
    }
    .profile-box {
        background-color: #0f172a;
        padding: 1rem;
        border-radius: 12px;
        border: 1px solid rgba(255,255,255,0.08);
        margin-bottom: 1rem;
    }
    .small-muted {
        color: #9ca3af;
        font-size: 0.95rem;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------
# APP STATE
# ----------------------------
if "step" not in st.session_state:
    st.session_state.step = "intro"

if "selected_answer" not in st.session_state:
    st.session_state.selected_answer = None

if "submitted" not in st.session_state:
    st.session_state.submitted = False

if "logic_profile" not in st.session_state:
    st.session_state.logic_profile = {
        "Bio-Intuition Trap": 0,
        "Equation Reflex": 0,
        "Directionality Error": 0,
        "Conservation Blind Spot": 0
    }

# ----------------------------
# HELPER FUNCTIONS
# ----------------------------
def render_header():
    st.markdown("""
    <div class="hero-box">
        <h1 style="margin-bottom: 0.25rem;">🚀 MCAT Physics: The Socratic Diagnostic</h1>
        <p style="font-size:1.05rem; margin-bottom:0.2rem;">
            Find the logic traps that are quietly capping your C/P score.
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.write("—")

def go_to(step_name: str):
    st.session_state.step = step_name
    st.rerun()

# ----------------------------
# UI
# ----------------------------
render_header()

if st.session_state.step == "intro":
    st.header("Stop memorizing. Start diagnosing.")
    st.write("""
Most pre-med students do not lose Physics points because they “forgot a formula.”

They lose points because they apply the **wrong mental model** under pressure:
- they trust biology-style intuition when physics needs conservation logic,
- they reach for equations before understanding the system,
- or they confuse what *feels true* with what must be true.

This tool is built to expose that hidden pattern.
""")

    st.markdown("""
    <div class="topic-box">
        Quick Demo: 1 Logic Challenge • ~2 minutes • Instant Thinking Profile
    </div>
    """, unsafe_allow_html=True)

    st.write("### What you’ll get")
    st.write("""
- Your likely error type
- A Socratic correction nudge
- A one-line mental model fix
- A preview of what your full diagnostic profile could look like
""")

    if st.button("Start 2-Minute Diagnostic", use_container_width=True):
        go_to("q1")

elif st.session_state.step == "q1":
    st.progress(25, text="Question 1 of 1")
    st.markdown("""
    <div class="topic-box">
        Topic: Fluids & Circulation
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Challenge 1: The Circulatory Trap")

    st.write("""
A blood vessel narrows so that its **radius is cut in half**.  
The **volumetric flow rate** \(Q\) remains constant.

What happens to the **velocity** of the blood?
""")

    st.caption("Choose the answer that best matches your current reasoning.")

    choice = st.radio(
        "Your conclusion:",
        [
            "Decreases — friction increases, so blood should slow down",
            "Increases — area decreases, so velocity must rise",
            "Stays the same — the same amount of blood is moving through"
        ],
        index=None,
        key="q1_choice"
    )

    if st.button("Submit Logic", use_container_width=True):
        if choice is None:
            st.warning("Please choose an answer first.")
        else:
            st.session_state.selected_answer = choice
            st.session_state.submitted = True
            st.rerun()

    if st.session_state.submitted:
        chosen = st.session_state.selected_answer

        if chosen == "Decreases — friction increases, so blood should slow down":
            st.session_state.logic_profile["Bio-Intuition Trap"] += 1
            st.session_state.logic_profile["Conservation Blind Spot"] += 1

            st.markdown("""
            <div class="diagnosis-box">
                <strong>🚨 Logic Gap Detected: The Bio-Intuition Trap</strong><br><br>
                You prioritized a <em>felt biological story</em> (“narrower = harder = slower”) 
                over the physics constraint that must hold first: <strong>mass conservation</strong>.
                <br><br>
                <strong>Likely hidden pattern:</strong> You sometimes reason from “difficulty” or “resistance”
                before checking what quantity is required to stay constant.
            </div>
            """, unsafe_allow_html=True)

            st.markdown("""
            <div class="nudge-box">
                <strong>Professor's Nudge:</strong><br><br>
                If the same amount of fluid must pass each second through both:
                <ul>
                    <li>a wide pipe, and</li>
                    <li>a narrow straw,</li>
                </ul>
                where must the fluid move faster to keep the same flow rate?
            </div>
            """, unsafe_allow_html=True)

            st.write("### Redirect Question")
            redirect = st.radio(
                "Your corrected reasoning:",
                [
                    "The narrow region must have a higher speed",
                    "The narrow region must have a lower speed"
                ],
                index=None,
                key="redirect_q1_wrong"
            )

            if redirect == "The narrow region must have a higher speed":
                st.markdown("""
                <div class="fix-box">
                    <strong>✅ Mental Model Fix</strong><br><br>
                    <strong>Flow fixed + area down → velocity must go up.</strong><br><br>
                    On the MCAT, this exact trap shows up whenever students trust a “friction story”
                    before checking continuity or conservation.
                </div>
                """, unsafe_allow_html=True)

                st.info("Estimated score impact: this style of reasoning can affect multiple C/P questions across fluids, circulation, and gas-flow logic.")

                if st.button("See My Diagnostic Profile", use_container_width=True):
                    go_to("results")

        elif chosen == "Increases — area decreases, so velocity must rise":
            st.session_state.logic_profile["Conservation Blind Spot"] += 0

            st.success("✅ Correct. You used the right governing idea first: conservation of flow.")

            st.markdown("""
            <div class="fix-box">
                <strong>Strong reasoning pattern detected:</strong><br><br>
                You correctly prioritized the physical constraint:
                <strong>if flow rate stays constant, a smaller area requires a higher speed.</strong>
                <br><br>
                This is exactly the kind of reasoning students often skip when they jump straight to vague intuition.
            </div>
            """, unsafe_allow_html=True)

            st.info("This is the kind of first-principles thinking that protects your score under pressure.")

            if st.button("See My Diagnostic Profile", use_container_width=True):
                go_to("results")

        elif chosen == "Stays the same — the same amount of blood is moving through":
            st.session_state.logic_profile["Equation Reflex"] += 1
            st.session_state.logic_profile["Conservation Blind Spot"] += 1

            st.markdown("""
            <div class="diagnosis-box">
                <strong>🚨 Logic Gap Detected: The Conservation Blind Spot</strong><br><br>
                You noticed that the same amount of blood moves through the vessel, which is good.
                But you stopped one step too early.
                <br><br>
                The key question is not just “how much fluid passes,” but
                <strong>how the system adjusts when the available area changes.</strong>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("""
            <div class="nudge-box">
                <strong>Professor's Nudge:</strong><br><br>
                If the same volume must get through in the same time, but the passageway gets smaller,
                does the fluid need:
                <ul>
                    <li>more speed,</li>
                    <li>less speed, or</li>
                    <li>exactly the same speed?</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

            redirect = st.radio(
                "Your corrected reasoning:",
                [
                    "More speed",
                    "Less speed",
                    "Same speed"
                ],
                index=None,
                key="redirect_q1_same"
            )

            if redirect == "More speed":
                st.markdown("""
                <div class="fix-box">
                    <strong>✅ Mental Model Fix</strong><br><br>
                    <strong>Same flow does not mean same speed.</strong><br><br>
                    If the cross-sectional area shrinks, velocity must increase to maintain the same flow rate.
                </div>
                """, unsafe_allow_html=True)

                st.info("This kind of oversight often causes students to miss otherwise easy MCAT physics questions.")

                if st.button("See My Diagnostic Profile", use_container_width=True):
                    go_to("results")

elif st.session_state.step == "results":
    st.progress(100, text="Diagnostic complete")

    st.header("Your Diagnostic Profile")

    profile = st.session_state.logic_profile

    # Determine dominant issue
    dominant_error = max(profile, key=profile.get)
    dominant_value = profile[dominant_error]

    st.markdown('<div class="profile-box">', unsafe_allow_html=True)
    st.subheader("🧠 Your current thinking pattern")

    if dominant_value == 0:
        st.write("You showed a strong first-principles response on this challenge.")
        st.write("That said, one question is not enough to build a full profile.")
    else:
        st.write(f"**Primary pattern detected:** {dominant_error}")

        if dominant_error == "Bio-Intuition Trap":
            st.write("""
You may be defaulting to **biological/common-sense storytelling** before checking the physics law that governs the system.
This often shows up in:
- fluids
- pressure
- circulation
- optics
- force/energy situations with real-world wording
""")
        elif dominant_error == "Equation Reflex":
            st.write("""
You may be seeing the problem, but not pushing the logic all the way through the physical consequences.
This often shows up when students remember the idea but don’t fully apply it.
""")
        elif dominant_error == "Directionality Error":
            st.write("""
You may understand the variables involved, but reverse the direction of the effect.
These errors are common in optics, circuits, and force questions.
""")
        elif dominant_error == "Conservation Blind Spot":
            st.write("""
You may be underusing conservation logic.
On the MCAT, many “hard” questions become easier once you identify what quantity must remain constant.
""")

    st.markdown("</div>", unsafe_allow_html=True)

    st.write("### Error intensity snapshot")
    st.write(f"- Bio-Intuition Trap: **{profile['Bio-Intuition Trap']}**")
    st.write(f"- Equation Reflex: **{profile['Equation Reflex']}**")
    st.write(f"- Directionality Error: **{profile['Directionality Error']}**")
    st.write(f"- Conservation Blind Spot: **{profile['Conservation Blind Spot']}**")

    st.write("### Why this matters")
    st.write("""
Students often think they need more content.  
What they often need instead is a **logic correction loop**:
1. detect the hidden reasoning error,
2. interrupt it,
3. replace it with the right mental model.
""")

    st.write("### What the full version could include")
    st.write("""
- 10–20 logic traps across major MCAT physics topics
- named error patterns
- repeated-pattern tracking
- targeted “Professor Nudges”
- one-line mental model repairs
- a final personalized thinking report
""")

    st.write("---")
    st.subheader("Get the full Socratic Workbook / early access")

    email = st.text_input("Enter your email:")
    st.caption("This can become your lead capture for the workbook, waitlist, or beta access.")

    if st.button("Join Waitlist", use_container_width=True):
        if email.strip():
            st.success(f"Thanks — you’re on the list: {email}")
            st.write("Next step: connect this to a Google Sheet, Airtable, ConvertKit, or MailerLite.")
        else:
            st.warning("Please enter an email address.")

    st.write("")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Try Again", use_container_width=True):
            st.session_state.step = "q1"
            st.session_state.selected_answer = None
            st.session_state.submitted = False
            st.session_state.logic_profile = {
                "Bio-Intuition Trap": 0,
                "Equation Reflex": 0,
                "Directionality Error": 0,
                "Conservation Blind Spot": 0
            }
            st.rerun()

    with col2:
        if st.button("Back to Intro", use_container_width=True):
            st.session_state.step = "intro"
            st.session_state.selected_answer = None
            st.session_state.submitted = False
            st.session_state.logic_profile = {
                "Bio-Intuition Trap": 0,
                "Equation Reflex": 0,
                "Directionality Error": 0,
                "Conservation Blind Spot": 0
            }
            st.rerun()
