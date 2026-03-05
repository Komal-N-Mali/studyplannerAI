import streamlit as st
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="AI Study Planner", page_icon="📚", layout="centered")

# ---------- CUSTOM STYLE ----------
st.markdown("""
<style>
.main {
    background-color: #f4f6f9;
}
h1 {
    color: #1f4e79;
    text-align: center;
}
.block-container {
    padding-top: 2rem;
}
.stButton>button {
    background-color: #1f77b4;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 16px;
}
.stButton>button:hover {
    background-color: #145a86;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.title("📚 AI Smart Study Planner")
st.write("### Enter your academic details to get a personalized study plan")

# ---------- LOAD DATA ----------
df = pd.read_csv("data.csv")

X = df[['GPA','Absences','StudyTimeWeekly','Tutoring','ParentalSupport']]
y = df['GradeClass']

model = DecisionTreeClassifier()
model.fit(X, y)

# ---------- INPUT SECTION ----------
st.markdown("## 🎯 Student Information")

col1, col2 = st.columns(2)

with col1:
    gpa = st.number_input("📊 GPA", 0.0, 10.0, step=0.1)
    absences = st.number_input("📅 Absences", 0, 50)

with col2:
    studytime = st.number_input("⏱ Study hours per week", 0, 50)
    tutoring = st.selectbox("👩‍🏫 Taking tutoring?", [0,1])
    support = st.selectbox("👪 Parental support level", [0,1,2])

st.markdown("---")

# ---------- BUTTON ----------
if st.button("✨ Generate Smart Study Plan"):

    input_df = pd.DataFrame([[gpa,absences,studytime,tutoring,support]],
                            columns=['GPA','Absences','StudyTimeWeekly','Tutoring','ParentalSupport'])

    result = model.predict(input_df)[0]

    st.markdown("## 📊 Prediction Result")

    if result >= 3:
        st.error("🔴 Low Performance Predicted")
        st.write("👉 Study 4–5 hours daily")
        st.write("👉 Reduce absences")
        st.write("👉 Take tutoring support")

        st.markdown("### 📅 Suggested Daily Plan")
        st.write("📚 Morning: 2 hrs study")
        st.write("📖 Afternoon: 1 hr revision")
        st.write("📝 Evening: Practice questions")

    elif result == 2:
        st.warning("🟡 Average Performance")
        st.write("👉 Study 3–4 hours daily")
        st.write("👉 Maintain attendance")

        st.markdown("### 📅 Suggested Daily Plan")
        st.write("📚 Morning: 1.5 hrs study")
        st.write("📖 Afternoon: 1 hr revision")
        st.write("📝 Evening: Light practice")

    else:
        st.success("🟢 Good Performance")
        st.write("👉 Continue current schedule")

        st.markdown("### 📅 Suggested Daily Plan")
        st.write("📚 Maintain current routine")
        st.write("📖 Focus on weak subjects")


