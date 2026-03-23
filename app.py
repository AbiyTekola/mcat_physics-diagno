import streamlit as st

# ----------------------------
# PAGE SETUP
# ----------------------------
st.set_page_config(
    page_title="MCAT Physics: The Socratic Diagnostic",
    page_icon="🚀",
    layout="centered"
)

# ----------------------------
# CUSTOM CSS
# ----------------------------
st.markdown("""
<style>
    .main {
        padding-top: 1.2rem;
    }
    .hero-box {
        padding: 1.2rem 1.2rem 0.9rem 1.2rem;
        border-radius: 16px;
        background: linear-gradient(135deg, #08111f, #0f172a);
        color: white;
        border: 1px solid rgba(255,255,255,0.08);
        margin-bottom: 1rem;
    }
    .topic-box {
        background-color: #17324e;
        padding: 0.85rem 1rem;
        border-radius: 12px;
        margin-top: 0.7rem;
        margin-bottom: 1.1rem;
        font-weight: 600;
        color: #7cc3ff;
    }
    .diagnosis-box {
        background-color: rgba(170, 40, 40, 0.14);
        border-left: 5px solid #ff6b6b;
        padding: 1rem;
        border-radius: 10px;
        margin-top: 1rem;
        margin-bottom: 1rem;
    }
    .nudge-box {
        background-color: rgba(170, 145, 20, 0.16);
        border-left: 5px solid #e0c94f;
        padding: 1rem;
        border-radius: 10px;
        margin-top: 0.8rem;
        margin-bottom: 1rem;
    }
    .fix-box {
        background-color: rgba(40, 130, 80, 0.14);
        border-left: 5px solid #43c983;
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
    .mini-card {
        background-color: #111827;
        padding: 0.9rem;
        border-radius: 12px;
        border: 1px solid rgba(255,255,255,0.06);
        margin-bottom: 0.8rem;
    }
    .muted {
        color: #9ca3af;
        font-size: 0.95rem;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------
# QUESTION BANK
# ----------------------------
QUESTIONS = [
    {
        "topic": "Fluids & Circulation",
        "title": "Challenge 1: The Circulatory Trap",
        "prompt": """
A blood vessel narrows so that its **radius is cut in half**.  
The **volumetric flow rate** remains constant.

What happens to the **velocity** of the blood?
""",
        "choices": [
            "Decreases — friction increases, so blood should slow down",
            "Increases — area decreases, so velocity must rise",
            "Stays the same — the same amount of blood is moving through"
        ],
        "correct": "Increases — area decreases, so velocity must rise",
        "wrong_feedback": {
            "Decreases — friction increases, so blood should slow down": {
                "error_type": "Bio-Intuition Trap",
                "diagnosis": """
You prioritized a **felt biology story** (“narrower = harder = slower”) before checking the physics rule that must govern first: **continuity / conservation of flow**.
""",
                "nudge": """
If the same amount of fluid must pass each second through both a **wide pipe** and a **narrow straw**, where must it move faster?
""",
                "redirect_choices": [
                    "The narrow region must have a higher speed",
                    "The narrow region must have a lower speed"
                ],
                "redirect_correct": "The narrow region must have a higher speed",
                "fix": "Flow fixed + area down → velocity must go up.",
                "impact": "This trap can cost points in fluids, circulation, and gas-flow reasoning."
            },
            "Stays the same — the same amount of blood is moving through": {
                "error_type": "Conservation Blind Spot",
                "diagnosis": """
You noticed the same amount of blood moves through the vessel, but stopped too early.  
The key is how the system adjusts when the **available area changes**.
""",
                "nudge": """
If the same volume must get through in the same time, but the passageway gets smaller, does the fluid need **more speed** or **less speed**?
""",
                "redirect_choices": [
                    "More speed",
                    "Less speed",
                    "Same speed"
                ],
                "redirect_correct": "More speed",
                "fix": "Same flow does not mean same speed. Smaller area forces higher speed.",
                "impact": "This oversight makes many otherwise-easy MCAT questions feel harder than they are."
            }
        }
    },
    {
        "topic": "Optics & Lenses",
        "title": "Challenge 2: The Correction Trap",
        "prompt": """
A patient is nearsighted (**myopia**), meaning distant images focus **in front of the retina**.

What kind of lens corrects this?
""",
        "choices": [
            "Converging (convex)",
            "Diverging (concave)",
            "Cylindrical"
        ],
        "correct": "Diverging (concave)",
        "wrong_feedback": {
            "Converging (convex)": {
                "error_type": "Directionality Error",
                "diagnosis": """
You recognized that vision needs “correction,” but reversed the **direction** of the correction.  
The eye is already converging light **too strongly**.
""",
                "nudge": """
If light is focusing **too early**, should we make the rays come together **faster** or **spread them slightly first**?
""",
                "redirect_choices": [
                    "Spread them slightly first",
                    "Make them come together faster"
                ],
                "redirect_correct": "Spread them slightly first",
                "fix": "Myopia = optical system too strong → use a diverging lens to weaken it.",
                "impact": "Direction mistakes are common in lenses, circuits, electric fields, and force questions."
            },
            "Cylindrical": {
                "error_type": "Term Association Trap",
                "diagnosis": """
You likely matched a medical-sounding answer to a vision problem without checking the underlying physics.  
Cylindrical lenses are for **astigmatism**, not standard myopia correction.
""",
                "nudge": """
Before choosing a lens, ask: is the issue that light focuses **too early**, **too late**, or in **different directions**?
""",
                "redirect_choices": [
                    "Too early",
                    "Too late",
                    "Different directions"
                ],
                "redirect_correct": "Too early",
                "fix": "For myopia, the image forms too early, so correction must reduce convergence.",
                "impact": "This kind of vocabulary-based guessing is costly under timed conditions."
            }
        }
    },
    {
        "topic": "Circuits & Current",
        "title": "Challenge 3: The Battery Trap",
        "prompt": """
A resistor in a simple circuit is replaced with a **larger resistance**, while the battery voltage stays the same.

What happens to the current?
""",
        "choices": [
            "Current increases because the battery pushes harder",
            "Current decreases because \( I = V/R \\)",
            "Current stays the same because the battery is unchanged"
        ],
        "correct": "Current decreases because \( I = V/R \\)",
        "wrong_feedback": {
            "Current increases because the battery pushes harder": {
                "error_type": "More-is-More Trap",
                "diagnosis": """
You may be blending effort language with physics.  
A bigger resistance does **not** make the battery “push harder.” The voltage is fixed.
""",
                "nudge": """
If \(V\) stays fixed and \(R\) gets bigger, what must happen to \(I = V/R\)?
""",
                "redirect_choices": [
                    "Current must decrease",
                    "Current must increase"
                ],
                "redirect_correct": "Current must decrease",
                "fix": "At fixed voltage, more resistance means less current.",
                "impact": "This trap appears whenever students confuse a stronger obstacle with a stronger output."
            },
            "Current stays the same because the battery is unchanged": {
                "error_type": "Equation Reflex",
                "diagnosis": """
You noticed the battery is unchanged, but missed that the circuit still depends on **both** voltage and resistance.
""",
                "nudge": """
Does a fixed numerator guarantee a fixed fraction if the denominator changes?
""",
                "redirect_choices": [
                    "No — increasing the denominator makes the value smaller",
                    "Yes — the value stays the same"
                ],
                "redirect_correct": "No — increasing the denominator makes the value smaller",
                "fix": "Fixed battery does not mean fixed current. Current depends on both \(V\) and \(R\).",
                "impact": "Students often miss easy circuit points by locking onto one variable and ignoring the other."
            }
        }
    },
    {
        "topic": "Force & Motion",
        "title": "Challenge 4: The Net Force Trap",
        "prompt": """
A box is pushed to the right with **12 N**. Friction pushes left with **12 N**.

What is true about the box's motion?
""",
        "choices": [
            "It must speed up because a force is being applied",
            "It can move at constant velocity because net force is zero",
            "It must be at rest because the forces cancel"
        ],
        "correct": "It can move at constant velocity because net force is zero",
        "wrong_feedback": {
            "It must speed up because a force is being applied": {
                "error_type": "Force Presence Bias",
                "diagnosis": """
You treated the presence of a force as enough to guarantee speeding up.  
But motion changes only when there is a **nonzero net force**.
""",
                "nudge": """
If one person pushes right with 12 N and another pushes left with 12 N, what is the **net force**?
""",
                "redirect_choices": [
                    "0 N",
                    "12 N to the right"
                ],
                "redirect_correct": "0 N",
                "fix": "Acceleration depends on net force, not just the existence of a force.",
                "impact": "This trap shows up in Newton’s laws, free-body diagrams, and work-energy reasoning."
            },
            "It must be at rest because the forces cancel": {
                "error_type": "Rest Assumption Trap",
                "diagnosis": """
You correctly saw that the forces cancel, but overreached: zero net force means **zero acceleration**, not necessarily zero velocity.
""",
                "nudge": """
Can an object keep moving at constant speed if the net force on it is zero?
""",
                "redirect_choices": [
                    "Yes",
                    "No"
                ],
                "redirect_correct": "Yes",
                "fix": "Zero net force means constant velocity is possible, including nonzero velocity.",
                "impact": "This is one of the most common Newton’s-law misunderstandings."
            }
        }
    },
    {
        "topic": "Pressure & Gases",
        "title": "Challenge 5: The Compression Trap",
        "prompt": """
A gas is compressed into **half its original volume** while the temperature stays constant.

What happens to the pressure?
""",
        "choices": [
            "Pressure doubles",
            "Pressure is cut in half",
            "Pressure stays the same"
        ],
        "correct": "Pressure doubles",
        "wrong_feedback": {
            "Pressure is cut in half": {
                "error_type": "Inverse Relationship Blindness",
                "diagnosis": """
You reversed the Boyle’s law relationship.  
At constant temperature, pressure and volume move in **opposite directions**.
""",
                "nudge": """
If particles are squeezed into less space but keep the same thermal behavior, do wall collisions happen **more often** or **less often**?
""",
                "redirect_choices": [
                    "More often",
                    "Less often"
                ],
                "redirect_correct": "More often",
                "fix": "At constant temperature, smaller volume means more frequent collisions and higher pressure.",
                "impact": "Inverse-relation errors appear all over the MCAT, especially in fluids, gases, and optics."
            },
            "Pressure stays the same": {
                "error_type": "State Variable Neglect",
                "diagnosis": """
You may be treating the gas as if nothing important changed, but volume is a core state variable.  
Changing it changes the collision environment.
""",
                "nudge": """
If the same particles occupy less space, does that reduce collisions, increase collisions, or leave them unchanged?
""",
                "redirect_choices": [
                    "Increase collisions",
                    "Reduce collisions",
                    "Leave them unchanged"
                ],
                "redirect_correct": "Increase collisions",
                "fix": "Compressing a gas at constant temperature increases collision frequency, so pressure rises.",
                "impact": "Ignoring state-variable changes causes avoidable misses on straightforward physics questions."
            }
        }
    }
]

ERROR_DESCRIPTIONS = {
    "Bio-Intuition Trap": "You sometimes trust a biologically plausible story before checking the physics law that must govern first.",
    "Conservation Blind Spot": "You may underuse continuity, conservation, or invariant quantities when they should be your first move.",
    "Directionality Error": "You often identify the right variables but reverse the direction of the effect.",
    "Term Association Trap": "You may be choosing based on familiar-sounding terminology rather than mechanism.",
    "More-is-More Trap": "You may assume that “more of one thing” automatically produces “more output,” even when the relation says otherwise.",
    "Equation Reflex": "You recognize a relationship, but don’t always push through what the variables imply physically.",
    "Force Presence Bias": "You may treat any applied force as enough to cause acceleration, even when forces balance.",
    "Rest Assumption Trap": "You may confuse zero acceleration with zero velocity.",
    "Inverse Relationship Blindness": "You may miss or reverse inverse relationships under pressure.",
    "State Variable Neglect": "You may ignore how changing a system variable alters the physical outcome."
}

# ----------------------------
# SESSION STATE
# ----------------------------
if "step" not in st.session_state:
    st.session_state.step = "intro"

if "q_index" not in st.session_state:
    st.session_state.q_index = 0

if "submitted" not in st.session_state:
    st.session_state.submitted = False

if "selected_answer" not in st.session_state:
    st.session_state.selected_answer = None

if "answers" not in st.session_state:
    st.session_state.answers = []

if "error_scores" not in st.session_state:
    st.session_state.error_scores = {k: 0 for k in ERROR_DESCRIPTIONS.keys()}

if "correct_count" not in st.session_state:
    st.session_state.correct_count = 0

if "redirect_complete" not in st.session_state:
    st.session_state.redirect_complete = False

# ----------------------------
# HELPERS
# ----------------------------
def reset_app():
    st.session_state.step = "intro"
    st.session_state.q_index = 0
    st.session_state.submitted = False
    st.session_state.selected_answer = None
    st.session_state.answers = []
    st.session_state.error_scores = {k: 0 for k in ERROR_DESCRIPTIONS.keys()}
    st.session_state.correct_count = 0
    st.session_state.redirect_complete = False

def go_to_results():
    st.session_state.step = "results"
    st.rerun()

def go_next():
    st.session_state.submitted = False
    st.session_state.selected_answer = None
    st.session_state.redirect_complete = False
    st.session_state.q_index += 1
    if st.session_state.q_index >= len(QUESTIONS):
        go_to_results()
    else:
        st.rerun()

def render_header():
    st.markdown("""
    <div class="hero-box">
        <h1 style="margin-bottom: 0.2rem;">🚀 MCAT Physics: The Socratic Diagnostic</h1>
        <p style="font-size:1.05rem; margin-bottom:0.15rem;">
            Find the logic traps that are quietly capping your C/P score.
        </p>
    </div>
    """, unsafe_allow_html=True)

def top_error_types(error_scores, n=3):
    ranked = sorted(error_scores.items(), key=lambda x: x[1], reverse=True)
    return [item for item in ranked if item[1] > 0][:n]

# ----------------------------
# UI
# ----------------------------
render_header()

if st.session_state.step == "intro":
    st.header("Stop memorizing. Start diagnosing.")
    st.write("""
Most pre-med students do not miss physics questions because they simply “forgot a formula.”

They miss them because they:
- trust intuition when the problem needs first principles,
- reverse the direction of an effect,
- or grab an equation without understanding the system.

This tool is built to expose those patterns quickly.
""")

    st.markdown("""
    <div class="topic-box">
        5-question demo • ~6 minutes • instant thinking profile
    </div>
    """, unsafe_allow_html=True)

    st.write("### What you’ll get")
    st.write("""
- named error types
- targeted Socratic nudges
- one-line mental model fixes
- a final “thinking profile”
""")

    if st.button("Start Diagnostic", use_container_width=True):
        st.session_state.step = "quiz"
        st.rerun()

elif st.session_state.step == "quiz":
    q = QUESTIONS[st.session_state.q_index]
    total = len(QUESTIONS)
    current_num = st.session_state.q_index + 1
    progress_pct = int((current_num - 1) / total * 100)

    st.progress(progress_pct, text=f"Question {current_num} of {total}")
    st.markdown(
        f"""
        <div class="topic-box">
            Topic: {q['topic']}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.subheader(q["title"])
    st.write(q["prompt"])
    st.caption("Choose the answer that best matches your current reasoning.")

    choice_key = f"choice_{st.session_state.q_index}"
    selected = st.radio(
        "Your conclusion:",
        q["choices"],
        index=None,
        key=choice_key
    )

    if not st.session_state.submitted:
        if st.button("Submit Logic", use_container_width=True):
            if selected is None:
                st.warning("Please choose an answer first.")
            else:
                st.session_state.selected_answer = selected
                st.session_state.submitted = True
                st.session_state.answers.append(
                    {
                        "question": q["title"],
                        "topic": q["topic"],
                        "selected": selected,
                        "correct": q["correct"]
                    }
                )
                if selected == q["correct"]:
                    st.session_state.correct_count += 1
                st.rerun()

    if st.session_state.submitted:
        chosen = st.session_state.selected_answer

        if chosen == q["correct"]:
            st.success("✅ Correct. You applied the right governing idea first.")

            st.markdown(f"""
            <div class="fix-box">
                <strong>Strong reasoning pattern detected</strong><br><br>
                You resisted the common trap and selected the answer that matches the underlying physics.
            </div>
            """, unsafe_allow_html=True)

            if st.session_state.q_index < total - 1:
                if st.button("Next Question", use_container_width=True):
                    go_next()
            else:
                if st.button("See My Diagnostic Report", use_container_width=True):
                    go_to_results()

        else:
            feedback = q["wrong_feedback"][chosen]
            error_type = feedback["error_type"]
            st.session_state.error_scores[error_type] += 1

            st.markdown(f"""
            <div class="diagnosis-box">
                <strong>🚨 Logic Gap Detected: {error_type}</strong><br><br>
                {feedback["diagnosis"]}
            </div>
            """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class="nudge-box">
                <strong>Professor's Nudge</strong><br><br>
                {feedback["nudge"]}
            </div>
            """, unsafe_allow_html=True)

            redirect_key = f"redirect_{st.session_state.q_index}"
            redirect = st.radio(
                "Your corrected reasoning:",
                feedback["redirect_choices"],
                index=None,
                key=redirect_key
            )

            if redirect == feedback["redirect_correct"]:
                st.session_state.redirect_complete = True
                st.markdown(f"""
                <div class="fix-box">
                    <strong>✅ Mental Model Fix</strong><br><br>
                    {feedback["fix"]}
                </div>
                """, unsafe_allow_html=True)

                st.info(f"Estimated score impact: {feedback['impact']}")

            if st.session_state.redirect_complete:
                if st.session_state.q_index < total - 1:
                    if st.button("Next Question", use_container_width=True):
                        go_next()
                else:
                    if st.button("See My Diagnostic Report", use_container_width=True):
                        go_to_results()

elif st.session_state.step == "results":
    st.progress(100, text="Diagnostic complete")

    st.header("Your Diagnostic Report")

    total = len(QUESTIONS)
    correct = st.session_state.correct_count
    top_errors = top_error_types(st.session_state.error_scores, n=3)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="mini-card">
            <strong>Questions Correct</strong><br><br>
            <span style="font-size: 1.6rem;">{correct}/{total}</span>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        dominant = top_errors[0][0] if top_errors else "No dominant trap detected"
        st.markdown(f"""
        <div class="mini-card">
            <strong>Dominant Pattern</strong><br><br>
            <span style="font-size: 1.1rem;">{dominant}</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="profile-box">', unsafe_allow_html=True)
    st.subheader("🧠 Your current thinking profile")

    if not top_errors:
        st.write("""
You showed solid first-principles reasoning across this mini-diagnostic.

That does **not** mean you’re finished — but it does suggest your biggest need may be:
- more topic exposure,
- more speed,
- or more passage-based practice,
rather than deep logic repair.
""")
    else:
        for i, (err, score) in enumerate(top_errors, start=1):
            st.write(f"**{i}. {err}** — intensity: **{score}**")
            st.write(ERROR_DESCRIPTIONS[err])

    st.markdown("</div>", unsafe_allow_html=True)

    st.write("### What this likely means on test day")
    if not top_errors:
        st.write("""
Your errors may be less about core reasoning and more about endurance, passage interpretation, or rushed execution.
""")
    else:
        primary = top_errors[0][0]
        if primary in ["Bio-Intuition Trap", "Conservation Blind Spot"]:
            st.write("""
You may be replacing governing physics laws with common-sense biological storytelling.  
That often causes avoidable misses in fluids, pressure, circulation, and gases.
""")
        elif primary in ["Directionality Error", "Inverse Relationship Blindness"]:
            st.write("""
You may understand the setup but reverse the effect.  
That kind of mistake is dangerous because it feels confident while still being wrong.
""")
        elif primary in ["Equation Reflex", "Term Association Trap"]:
            st.write("""
You may know enough vocabulary or equations to feel familiar with the problem,
but not enough mechanism to consistently reason through it under pressure.
""")
        else:
            st.write("""
Your main issue may be a hidden conceptual habit that turns otherwise-manageable questions into misses.
""")

    st.write("### Your answer review")
    for item in st.session_state.answers:
        is_correct = item["selected"] == item["correct"]
        icon = "✅" if is_correct else "❌"
        st.markdown(f"""
<div class="mini-card">
<strong>{icon} {item["question"]}</strong><br>
<span class="muted">{item["topic"]}</span><br><br>
<strong>Your answer:</strong> {item["selected"]}<br>
<strong>Correct answer:</strong> {item["correct"]}
</div>
""", unsafe_allow_html=True)

    st.write("### What the full product could include")
    st.write("""
- 25+ named MCAT physics traps
- topic-by-topic diagnosis across optics, fluids, circuits, forces, energy, and waves
- repeated-pattern tracking
- a “Professor Nudge” correction loop
- personalized logic reports
- a workbook or AI tutor follow-up based on your dominant error profile
""")

    st.write("---")
    st.subheader("Get the workbook / beta access")

    email = st.text_input("Enter your email:")
    st.caption("Connect this later to Google Sheets, Airtable, ConvertKit, MailerLite, or Beehiiv.")

    if st.button("Join Waitlist", use_container_width=True):
        if email.strip():
            st.success(f"Thanks — you're on the list: {email}")
        else:
            st.warning("Please enter an email address.")

    c1, c2 = st.columns(2)
    with c1:
        if st.button("Retake Diagnostic", use_container_width=True):
            reset_app()
            st.session_state.step = "quiz"
            st.rerun()
    with c2:
        if st.button("Back to Intro", use_container_width=True):
            reset_app()
            st.rerun()
