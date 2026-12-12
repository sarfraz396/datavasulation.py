
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

# Student data
ids = np.array([1,2,3,4,5,6,7,8,9,10])
names = np.array([
    'Ali', 'Ahmed', 'Sara', 'Ayesha', 'Alia',
    'Ahmed khan', 'Sara Ali', 'Ayesha Tanveer',
    'Sariaa Ali', 'Ayesha Khan'
])
classes = np.array([
    '9th','10th','11th',None,'11th',
    '10th','12th',None,'12th','11th'
])
gender = np.array([
    'male','male','female','female','female',
    'male','female','female','female',None
])
maths = np.array([80,90,70,95,83,None,75,94,32,42])
english = np.array([75,85,None,60,87,30,50,95,44,77])
attendance = np.array([90,95,80,100,80,90,70,95,None,42])

df = pd.DataFrame({
    'ID': ids,
    'Name': names,
    'Class': classes,
    'Gender': gender,
    'Maths': maths,
    'English': english,
    'Attendance': attendance
})

# Data cleaning
df['Class'] = df['Class'].fillna('Unknown')
df['Gender'] = df['Gender'].fillna('Unknown')

df['Maths'] = df['Maths'].fillna(df['Maths'].mean())
df['English'] = df['English'].fillna(df['English'].mean())

df['Attendance'] = df['Attendance'].fillna(33)

# Calculations
df['Total Marks'] = df['Maths'] + df['English']
df['Average Marks'] = df['Total Marks'] / 2

df['Result'] = df['Average Marks'].apply(
    lambda x: 'Pass' if x >= 50 else 'Fail'
)

def grade(marks):
    if marks >= 80:
        return 'A'
    elif marks >= 60:
        return 'B'
    elif marks >= 50:
        return 'C'
    else:
        return 'F'

df['Grade'] = df['Average Marks'].apply(grade)

df = df.sort_values(
    'Average Marks',
    ascending=False
)

# Dashboard title
st.title("🎓 Student Performance Dashboard")
st.write("Student academic performance and attendance analysis")

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", len(df))
col2.metric("Average Marks", round(df['Average Marks'].mean(), 2))
col3.metric("Pass Students", (df['Result'] == 'Pass').sum())
col4.metric("Fail Students", (df['Result'] == 'Fail').sum())

st.divider()

# Graphs
fig, ax = plt.subplots(2, 2, figsize=(12, 9))

# Class wise average
class_avg = df.groupby('Class')['Average Marks'].mean()

ax[0, 0].bar(class_avg.index, class_avg.values)
ax[0, 0].set_title("Class Wise Average Marks")
ax[0, 0].set_ylabel("Average Marks")

# Pass vs fail
result_count = df['Result'].value_counts()

ax[0, 1].pie(
    result_count.values,
    labels=result_count.index,
    autopct='%1.1f%%'
)
ax[0, 1].set_title("Pass vs Fail")

# Attendance vs average marks
ax[1, 0].scatter(
    df['Attendance'],
    df['Average Marks']
)
ax[1, 0].set_title("Attendance vs Average Marks")
ax[1, 0].set_xlabel("Attendance")
ax[1, 0].set_ylabel("Average Marks")

# Marks distribution
ax[1, 1].hist(df['Average Marks'], bins=5)
ax[1, 1].set_title("Marks Distribution")
ax[1, 1].set_xlabel("Average Marks")

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.divider()

# Student records
st.subheader("📋 Student Records")

st.dataframe(
    df.round(2),
    use_container_width=True,
    hide_index=True
)

# Grade analysis
st.subheader("Grade Analysis")
st.bar_chart(df['Grade'].value_counts())
