import streamlit as st

st.title("Student Login Form")

with st.form("Login_Form"):
     
     name = st.text_input("Full name")
     email= st.text_input("Email")
     password= st.text_input("Password",type ="password")
     mobile = st.text_input("Mobile Number")
     age = st.text_input("age")
     
     gender = st.radio("Gender",["Male","Female","Other"])
     course = st.selectbox("Course",["BCA","B.Tech","MCA","IT"])
     address =st.text_area("Address")
     agree = st.checkbox("I agree to the terms and conditions")
     submit = st.form_submit_button("SUBMIT")

     if submit:
          if not agree:
               st.warning("You must agree to continue.")
          else:
               st.success("Submit Successfully")
               st.write("Name:",name)
               st.write("Email:",email)
               st.write("Mobile Numeber:",mobile)
               st.write("Age:",age)
               st.write("Gender:",gender)
               st.write("Course:",course)
               st.write("Address:",address)