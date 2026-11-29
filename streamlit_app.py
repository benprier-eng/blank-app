import streamlit as st
st.set_page_config (page_title="Sign in to get started." , layout="centered")
user = st.text_input("What is your exact ID number")

def loading_screen():
    st.title("Sign in to get started.")
def moderator_screen():
    st.title("Moderator Dashboard")
def voulenteer_screen():
    st.title("Voulenteer Dashboard")
    
moderator_id = ["1234", "1111"]
authorized_id = ["2222","3333","4444"]

loading_screen()

if user in moderator_id:
    moderator_screen()

elif user in authorized_id:
    voulenteer_screen()
else: 
    st.error("Not a valid user, please try again")
 
