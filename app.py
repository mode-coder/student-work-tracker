import streamlit as st
import hashlib

# --- CONFIG ---
st.set_page_config(page_title="Secure Student Portal", layout="wide")

# --- SECURE DATABASE (Mock) ---
# In a real app, passwords would be hashed and stored in a SQL database
if 'db' not in st.session_state:
    st.session_state.db = {
        "Teacher": {"pwd": "admin123", "role": "teacher", "name": "Admin Teacher"},
        "S001": {"pwd": "password123", "role": "student", "name": "Alex Johnson"},
        "S002": {"pwd": "mypassword", "role": "student", "name": "Maria Garcia"},
        "P001": {"pwd": "parentpwd", "role": "parent", "target": "S001", "name": "Mr. Johnson"}
    }

# --- LOGIN LOGIC ---
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False

def login():
    st.title("🛡️ School Work Tracker - Login")
    with st.container(border=True):
        user_id = st.text_input("User ID")
        password = st.text_input("Password", type="password")
        
        if st.button("Login"):
            if user_id in st.session_state.db and st.session_state.db[user_id]["pwd"] == password:
                st.session_state.authenticated = True
                st.session_state.user_id = user_id
                st.session_state.role = st.session_state.db[user_id]["role"]
                st.session_state.user_name = st.session_state.db[user_id]["name"]
                st.rerun()
            else:
                st.error("❌ Invalid ID or Password")

def logout():
    st.session_state.authenticated = False
    st.rerun()

# --- MAIN APP FLOW ---
if not st.session_state.authenticated:
    login()
else:
    st.sidebar.write(f"👤 Logged in as: **{st.session_state.user_name}**")
    if st.sidebar.button("Logout"):
        logout()

    # --- ROLE-BASED ACCESS CONTROL (RBAC) ---
    if st.session_state.role == "teacher":
        st.title("🍎 Teacher Dashboard")
        st.write("You have full access to all student records.")
        # [Insert Teacher functions here from previous versions]

    elif st.session_state.role == "student":
        st.title(f"👋 Welcome, {st.session_state.user_name}")
        st.write("You can only see your assignments and feedback.")
        # Filter logic is now automatic because user_id is locked to session_state
        # [Insert Student functions here from previous versions]

    elif st.session_state.role == "parent":
        target_student = st.session_state.db[st.session_state.user_id]["target"]
        st.title(f"👪 Parent Portal for {target_student}")
        # [Insert Parent viewing logic here]
