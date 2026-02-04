import streamlit as st
st.title("basic calculator app")
num1=st.number_input("enter first number:")
num2=st.number_input("enter second number:")

operation=st.selectbox("select operation:",["add","sub","mul","div"])
if st.button("calculate"):
    if operation=="add":
        st.write("answer:",num1+num2)
    elif operation=="sub":
        st.write("answer:",num1-num2) 
    elif operation=="mul":
        st.write("answer:",num1*num2)
    elif operation =="div":  
        if num2==0:
            st.write("cannot divide by zero")
        else:
            st.write("answer:",num1/num2)                 