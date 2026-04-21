import streamlit as st
import pandas as pd

# -----------------------------
# TITLE
# -----------------------------
st.title("🎓 AI Personalized Learning System")

# -----------------------------
# LOAD DATA
# -----------------------------
try:
    df = pd.read_csv("assessments.csv")
except:
    st.error("❌ assessments.csv file not found. Please put it in same folder as app.py")
    st.stop()

# -----------------------------
# SELECT STUDENT
# -----------------------------
student = st.selectbox("👤 Select Student", df["student_id"].unique())

student_data = df[df["student_id"] == student].copy()

# -----------------------------
# AI LOGIC (Recommendation Engine)
# -----------------------------
def recommend(row):
    if row["correct"] == 0:
        return "🔁 Revise Topic"
    elif row["time_taken"] > 60:
        return "📚 Practice More"
    else:
        return "🚀 Go to Next Topic"

# -----------------------------
# DIFFICULTY ADJUSTMENT
# -----------------------------
def difficulty(row):
    if row["correct"] == 0:
        return "Easy"
    elif row["time_taken"] > 60:
        return "Medium"
    else:
        return "Hard"

# -----------------------------
# EXPLANATION (WHY?)
# -----------------------------
def explain(row):
    if row["correct"] == 0:
        return "You made mistakes, so you need revision"
    elif row["time_taken"] > 60:
        return "You are taking more time, so practice more"
    else:
        return "You are doing well, move to next topic"

# -----------------------------
# APPLY AI
# -----------------------------
student_data["Recommendation"] = student_data.apply(recommend, axis=1)
student_data["Difficulty"] = student_data.apply(difficulty, axis=1)
student_data["Explanation"] = student_data.apply(explain, axis=1)

# -----------------------------
# STUDENT DATA VIEW
# -----------------------------
st.subheader("📊 Student Performance")
st.dataframe(student_data)

# -----------------------------
# LEARNING PATH VIEW
# -----------------------------
st.subheader("🛤 Learning Path")

student_data["Status"] = student_data["correct"].apply(
    lambda x: "✅ Completed" if x == 1 else "❌ Needs Work"
)

st.dataframe(student_data[["topic_id", "Status", "Recommendation", "Difficulty"]])

# -----------------------------
# PROGRESS BAR
# -----------------------------
st.subheader("📈 Progress")

progress = student_data["correct"].mean()

st.progress(float(progress))
st.write(f"Progress Score: {round(progress * 100, 2)}%")

# -----------------------------
# EXPLAINABILITY PANEL
# -----------------------------
st.subheader("💡 Why am I learning this?")

st.dataframe(student_data[["topic_id", "Explanation"]])

# -----------------------------
# TEACHER DASHBOARD
# -----------------------------
st.subheader("👩‍🏫 Teacher Dashboard")

teacher_view = df.groupby("student_id")["correct"].mean().reset_index()
teacher_view.columns = ["Student", "Average Score"]

st.dataframe(teacher_view)

# -----------------------------
# COHORT VIEW
# -----------------------------
st.subheader("👥 Cohort Performance")

cohort = df.groupby("topic_id")["correct"].mean()

st.bar_chart(cohort)

# -----------------------------
# PROGRESS PREDICTION (SIMPLE)
# -----------------------------
st.subheader("⏳ Estimated Completion")

total_topics = student_data["topic_id"].nunique()
completed = student_data["correct"].sum()

if completed > 0:
    rate = completed / len(student_data)
    remaining = total_topics - completed
    estimate_days = int(remaining / rate) if rate > 0 else "N/A"
else:
    estimate_days = "N/A"

st.write(f"Estimated days to complete: {estimate_days}")

