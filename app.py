import streamlit as st

# Setup Page
st.set_page_config(page_title="MCAT Physics Logic Fixer", page_icon="🚀")

# --- APP STATE ---
if 'step' not in st.session_state:
    st.session_state.step = 'intro'

# --- UI ELEMENTS ---
st.title("The MCAT 'Physics-to-Med' Diagnostic")
st.write("---")

if st.session_state.step == 'intro':
    st.header("Stop Studying. Start Thinking.")
    st.write("""
    Most pre-meds fail the physics section because they think like Biologists (Intuition/Memorization) 
    instead of Physicists (First Principles). 
    
    **Try this 1-question diagnostic to see your logic gap.**
    """)
    if st.button("Start Diagnostic"):
        st.session_state.step = 'q1'
        st.rerun()

elif st.session_state.step == 'q1':
    st.subheader("The Circulatory Trap")
    st.write("A blood vessel narrows (radius is halved). Volumetric flow rate ($Q$) is constant. What happens to the velocity of the blood?")
    
    choice = st.radio("Your Answer:", ["Decreases (Friction increases)", "Increases (Area decreases)", "Stays the same"], index=None)
    
    if st.button("Submit Answer"):
        if choice == "Decreases (Friction increases)":
            st.error("🚨 LOGIC GAP DETECTED: The 'Bio-Intuition' Trap.")
            st.info("**Socratic Nudge:** If 1 liter of water must pass through a wide pipe and a straw in the same second, where must the water move faster to 'keep up'?")
            if st.button("I see it now! Next: Get My Full Report"):
                st.session_state.step = 'conversion'
                st.rerun()
        elif choice == "Increases (Area decreases)":
            st.success("✅ Correct! You applied the Continuity Equation ($A_1v_1 = A_2v_2$).")
            st.session_state.step = 'conversion'
            st.rerun()

elif st.session_state.step == 'conversion':
    st.header("Your Diagnostic Result")
    st.write("You have the 'Physiology Bias'. You prioritize felt friction over mass conservation.")
    st.write("---")
    st.subheader("Want the 'Top 10 Physics Logic Fixes' for the MCAT?")
    st.write("I am a Physics PhD & Professor. I've mapped the 10 specific ways pre-med brains break on this exam.")
    
    email = st.text_input("Enter your email to get the full Socratic Workbook:")
    if st.button("Join the Waitlist"):
        st.write(f"Thanks! I'll reach out to {email} soon.")
        # In a real app, you'd save this to a database or Google Sheet
