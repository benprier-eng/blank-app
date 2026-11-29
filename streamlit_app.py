import streamlit as st
st.set_page_config (page_title="Sign in to get started." , layout="centered")
st.title("Sign in to get started.")
user = st.text_input("What is your exact ID number")

moderator_id = ["1234", "1111"]
authorized_id = ["2222","3333","4444"]

if user in moderator_id:
    def moderator_screen():
        st.title("Moderator Dashboard")
elif user in authorized_id:
    def voulenteer_screen():
        st.title("Voulenteer Dashboard")
else: 
    st.error("Not a valid user, please try again")
