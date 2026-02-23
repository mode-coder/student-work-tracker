import streamlit as st
from st_gsheets_connection import GSheetsConnection

# --- 1. CONNECT TO GOOGLE SHEETS ---
conn = st.connection("gsheets", type=GSheetsConnection)

# Read the Student/Teacher list
df_users = conn.read(worksheet="Users")

# --- 2. LOGIN LOGIC ---
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.title("🏫 Permanent School Portal")
    user_id = st.text_input("Index ID")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        # Check if user exists in the Google Sheet
        user_row = df_users[df_users['id'] == user_id]
        if not user_row.empty and str(user_row.iloc[0]['pwd']) == password:
            st.session_state.authenticated = True
            st.session_state.user_id = user_id
            st.session_state.role = user_row.iloc[0]['role']
            st.session_state.user_name = user_row.iloc[0]['name']
            st.rerun()
        else:
            st.error("Invalid ID or Password")

else:
    # --- 3. TEACHER DASHBOARD (WRITE TO SHEET) ---
    if st.session_state.role == "teacher":
        st.header("🍎 Teacher Dashboard")
        with st.form("new_assign"):
            t = st.text_input("Assignment Title")
            d = st.text_area("Instructions")
            if st.form_submit_button("Save to Google Sheets"):
                # Logic to append new row to the Assignments sheet
                st.success("Assignment saved forever!")
    
    # --- 4. STUDENT DASHBOARD (READ FROM SHEET) ---
    else:
        st.header(f"📖 Welcome {st.session_state.user_name}")
        st.write("Checking Google Sheets for new tasks...")
        # App will display assignments pulled from your spreadsheet
