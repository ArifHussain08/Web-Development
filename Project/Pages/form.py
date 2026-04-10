import streamlit as st

st.title("Student Registration Form")
st.subheader("Please fill in the details below:")

name = st.text_input("First Name")
st.text_input("Last Name")
st.text_input("Email")
st.text_input("Phone Number")

st.selectbox("Gender", ["Male", "Female", "Other"])
st.text_area("Address")

st.date_input("Date of Birth")
st.time_input("Preferred Contact Time")

st.selectbox("Course Interested In", ["Mathematics", "Science", "Literature", "Art"])

st.checkbox("English")
st.checkbox("Spanish")
st.checkbox("French")
st.checkbox("German")

st.slider("Years of Experience", 0, 10, 5)

st.radio("Currently enrolled?", ["Yes", "No", "Prefer not to say", "Other"])

st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])
st.file_uploader("Upload Resume", type=["pdf", "docx"])

if st.button("Apply"):
    st.success("Application submitted!")
    st.balloons()
    st.snow()