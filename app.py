import streamlit as st

st.title("📚 AI Study Planner")

st.write("Plan your study schedule smartly!")

subjects = st.text_area("Enter subjects (comma separated)")
hours = st.number_input("Hours available per day", min_value=1)

if st.button("Generate Plan"):
    subject_list = [s.strip() for s in subjects.split(",")]
    
    if len(subject_list) == 0:
        st.error("Please enter subjects")
    else:
        time_per_subject = hours / len(subject_list)
        
        st.subheader("📅 Your Study Plan")
        
        for subject in subject_list:
            st.write(f"📘 {subject} → {round(time_per_subject, 2)} hours/day")
        
        # AI Suggestions
        st.subheader("💡 Suggestions")
        
        if hours < 3:
            st.warning("Try to increase study hours for better results")
        elif hours > 8:
            st.warning("Avoid burnout. Take breaks!")
        else:
            st.success("Balanced study schedule 👍")