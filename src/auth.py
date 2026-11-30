import requests
import streamlit as st


def verify_firebase_login(email, password):
    api_key = st.secrets["FIREBASE_API_KEY"].strip()
    host = "://googleapis.com"
    endpoint = "/v1/accounts:signInWithPassword"
    url = f"https://{host}{endpoint}?key={api_key}"

    payload = {
        "email": email.strip(),
        "password": password,
        "returnSecureToken": True,
    }
    response = requests.post(url, json=payload, timeout=10)
    return response.json()


def require_login():
    if "authenticated_user" not in st.session_state:
        st.session_state.authenticated_user = None

    # Show logout button in sidebar if already logged in
    if st.session_state.authenticated_user:
        if st.sidebar.button("Logout"):
            st.session_state.authenticated_user = None
            st.rerun()
        return

    # Display login screen
    st.title("Client Portal Login")
    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")

    if submit:
        result = verify_firebase_login(email, password)
        if "idToken" in result:
            user_email = result.get("email", "").lower()
            allowed_email = st.secrets["ALLOWED_CLIENT_EMAIL"].strip().lower()

            if user_email == allowed_email:
                st.session_state.authenticated_user = user_email
                st.rerun()
            else:
                st.error(
                    "Access Denied: Your account is not authorized for this dashboard."
                )
        else:
            st.error("Invalid email or password.")

    # Stop the rest of app.py from loading until logged in
    st.stop()
