import streamlit as st
st.set_page_config (page_title="Sign in to get started." , layout="centered")

moderator_id = ["1234", "1111"]
authorized_id = ["2222","3333","4444"]

def loading_screen():
    st.title("Sign in to get started.")
    user = st.text_input("What is your exact ID number")
    return user

def moderator_screen():
    st.title("Moderator Dashboard")
def voulenteer_screen():
    st.title("Volunteer Dashboard")

@st.fragment(run_every = "5s")
def activity_check():
	elapsed_time = time.time() - st.session_state ["Last activity"]
	if elapsed_time >= 60:
		st.session_state["page"] = "login"
		st.rerun()

def record_activity():
	st.session_state ["Last activity"] = time.time()


if "page" not in st.session_state:
    st.session_state["page"] = "login"
    
if st.session_state["page"] == "login":
    user = loading_screen()

    if user in moderator_id:
        st.session_state["page"] = "moderator"
        st.rerun()

    elif user in authorized_id:
        st.session_state["page"] = "volunteer"
        st.rerun()

    elif user != "":
        st.error("Not a valid user, please try again")

elif st.session_state["page"] == "moderator":
    moderator_screen()

elif st.session_state["page"] == "volunteer":
    voulenteer_screen()
else: 
    st.error("Not a valid user, please try again")
 
