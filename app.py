import streamlit as st

# --- CONFIGURATION ---
st.set_page_config(page_title="MCAT Physics Logic Fixer", page_icon="🧪")

# --- SESSION STATE MANAGEMENT ---
if 'step' not in st.session_state:
    st.session_state.step = 0
if 'show_hint' not in st.session_state:
    st.session_state.show_hint = False

# --- DATA: THE 5 LOGIC TRAPS ---
questions = [
    {
        "topic": "Fluids & Continuity",
        "q": "A blood vessel narrows (radius is halved). Volumetric flow rate ($Q$) is constant. What happens to the velocity of the blood?",
        "options": ["Decreases", "Increases", "Stays the same"],
        "correct": "Increases",
        "trap": "The 'Friction' Trap: You're thinking about resistance (Bio), rather than Conservation of Mass ($A_1v_1 = A_2v_2$).",
        "hint": "If 1L of fluid must pass through a wide pipe and a thin straw in the same second, where must it move faster to get through?"
    },
    {
        "topic": "Circuits & Power",
        "q": "Two identical resistors are moved from a series configuration to a parallel configuration across the same battery. What happens to the total power dissipated?",
        "options": ["Decreases", "Increases", "Stays the same"],
        "correct": "Increases",
        "trap": "The 'More is More' Trap: You assumed more paths mean more resistance. In parallel, $R_{total}$ actually drops. Since $P = V^2/R$, power goes up.",
        "hint": "Does adding a second parallel 'lane' on a highway make it harder or easier for current to flow through the whole circuit?"
    },
    {
        "topic": "Electrostatics",
        "q": "A positive test charge is moved closer to a fixed positive source charge. What happens to the Electric Potential Energy ($U$) of the system?",
        "options": ["Increases", "Decreases", "Stays the same"],
        "correct": "Increases",
        "trap": "The 'Distance' Trap: Many students confuse Field Strength with Potential Energy. Moving 'against' a repulsive force requires work.",
        "hint": "Think of this like a spring. If you force two repelling magnets together, are you storing energy in the system or releasing it?"
    },
    {
        "topic": "Waves & Sound",
        "q": "A sound source moves away from a stationary observer. What happens to the speed of the sound wave in the air?",
        "options": ["Increases", "Decreases", "Stays the same"],
        "correct": "Stays the same",
        "trap": "The 'Doppler Speed' Trap: You're conflating frequency shift with wave speed. Wave speed is a property of the *medium* (air), not the source's motion.",
        "hint": "If you throw a ball off a moving truck, the ball's speed changes. But if you shout from a moving truck, does the air suddenly change how fast it carries vibrations?"
    },
    {
        "topic": "Optics & Lenses",
        "q": "A patient is nearsighted (myopia), meaning images focus in front of the retina. What type of lens is needed to shift the focal point back onto the retina?",
        "options": ["Converging (Convex)", "Diverging (Concave)", "Cylindrical"],
        "correct": "Diverging (Concave)",
        "trap": "The 'Correction' Trap: If you guessed converging, you're trying to 'add' power to an eye that is already converging light too strongly.",
        "hint": "If the light is 'falling short' (focusing too early), do we need to bring the rays together faster, or spread them out slightly before they hit the eye?"
    }
]

# --- UI LOGIC ---
st.title("🚀 MCAT Physics: The Socratic Diagnostic")
st.write("Find the 'Bio-Logic' traps that are capping your C/P score.")
st.write("---")

if st.session_state.step < len(questions):
    current_q = questions[st.session_state.step]
    
    st.info(f"Topic: {current_q['topic']}")
    st.subheader(f"Challenge {st.session_state.step + 1}")
    st.write(current_q['q'])
    
    user_choice = st.radio("Select your logical conclusion:", current_q['options'], index=None, key=f"q_{st.session_state.step}")

    if st.button("Submit Logic"):
        if user_choice == current_q['correct']:
            st.success("✅ Correct! Your physical intuition is solid here.")
            if st.button("Move to Next Challenge"):
                st.session_state.step += 1
                st.session_state.show_hint = False
                st.rerun()
        else:
            st.error(f"🚨 Logic Gap Detected: {current_q['trap']}")
            st.session_state.show_hint = True
            
    if st.session_state.show_hint:
        st.warning(f"**Professor's Nudge:** {current_q['hint']}")
        if st.button("I see the logic now! Next Question"):
            st.session_state.step += 1
            st.session_state.show_hint = False
            st.rerun()

else:
    st.balloons()
    st.header("Diagnostic Complete!")
    st.write("You've navigated the top 'Bio-to-Physics' logic traps.")
    st.write("---")
    st.subheader("Want the full 'PhD Socratic Workbook'?")
    st.write("I'm a Physics Professor. I've mapped 50 more of these traps. Join the waitlist for the full tool.")
    
    email = st.text_input("Email Address:")
    if st.button("Get Early Access"):
        st.write(f"Perfect. I'll send the Logic Map to {email} soon.")
