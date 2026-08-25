import streamlit as st

st.set_page_config(
    page_title="My Streamlit App",
    page_icon="🚀",
    layout="wide",
)

st.title("Welcome to My Streamlit App")
st.divider()

name = st.text_input("Enter your name:")

python_score = st.slider("Python", 0, 100, 50)
cloud_score = st.slider("Cloud", 0, 100, 70)
database_score = st.slider("Database", 0, 100, 750)

score = {
    "Python": python_score,
    "Cloud": cloud_score,
    "Database": database_score,
}
def calculate_average(student_scores):
    total_score = sum(student_scores.values())
    average_score = total_score / len(student_scores)
    return average_score

def get_grade(average_score):
        if average_score >= 70:
            return "Distinction"
        elif average_score >= 60:
            return "Merit"
        elif average_score >= 40:
            return "Pass"
        else:
            return "F"

if st.button("Calculate Average" , use_container_width=True):
    if not name:
        st.warning("Please enter student name.")
    else:
            average_score = calculate_average(score)
            grade = get_grade(average_score)
            st.success(f"Student Name: {name}")
            st.success(f"Average Score: {average_score:.2f}")
            st.success(f"Grade: {grade}")