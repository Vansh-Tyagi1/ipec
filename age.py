import streamlit as st
st.title("age & city")
age=st.slider("enter your age:",1,100)
city=st.selectbox("select your city:",["mumbai","delhi","goa"])
if st.button("submit"):
    st.write("your age:",age)
    st.write("your city:",city)