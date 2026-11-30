import requests
import streamlit as st


def apply_clean_ui():
    """Hides default Streamlit internal header and footer elements."""
    st.markdown(
        """
        <style>
            [data-testid="stToolbar"] {visibility: hidden; display: none;}
            header[data-testid="stHeader"] {visibility: hidden; display: none;}
            footer {visibility: hidden; display: none;}
        </style>
        """,
        unsafe_allow_html=True,
    )


def verify_firebase_login(email, password):
    """Authenticates email and password against Firebase Auth REST API."""
    api_key = st.secrets["FIREBASE_API_KEY"].strip()
    protocol = "https://"
    domain = "identitytoolkit" + "." + "googleapis" + "." + "com"
    path = "/v1/accounts:signInWithPassword"
    url = protocol + domain + path

    payload = {
        "email": email.strip(),
        "password": password,
        "returnSecureToken": True,
    }
    response = requests.post(
        url, params={"key": api_key}, json=payload, timeout=10
    )
    return response.json()


def send_password_reset(email):
    """Sends a Firebase password reset email via REST API."""
    api_key = st.secrets["FIREBASE_API_KEY"].strip()
    protocol = "https://"
    domain = "identitytoolkit" + "." + "googleapis" + "." + "com"
    path = "/v1/accounts:sendOobCode"
    url = protocol + domain + path

    payload = {
        "requestType": "PASSWORD_RESET",
        "email": email.strip(),
    }
    response = requests.post(
        url, params={"key": api_key}, json=payload, timeout=10
    )
    return response.json()


def require_login(app_title="Client Dashboard", app_icon="📊"):
    """Sets page config dynamically and blocks app execution until the authorized client signs in."""
    if "authenticated_user" not in st.session_state:
        st.session_state.authenticated_user = None

    # Show generic lock tab before login; show real project title/icon after login
    if not st.session_state.authenticated_user:
        st.set_page_config(
            page_title="Client Portal Login",
            page_icon="🔒",
            layout="centered",
            menu_items=None,
        )
    else:
        st.set_page_config(
            page_title=app_title,
            page_icon=app_icon,
            layout="wide",
            menu_items=None,
        )

    apply_clean_ui()

    # Show logout button in sidebar once logged in
    if st.session_state.authenticated_user:
        if st.sidebar.button("Logout"):
            st.session_state.authenticated_user = None
            st.rerun()
        return

    # Display centered login title and form
    st.markdown(
        "<h1 style='text-align: center;'>Client Portal Login</h1>",
        unsafe_allow_html=True,
    )
    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        col1, col2 = st.columns(2)
        with col1:
            submit = st.form_submit_button("Login", use_container_width=True)
        with col2:
            forgot = st.form_submit_button(
                "Forgot Password?", use_container_width=True
            )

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
            error_msg = result.get("error", {}).get(
                "message", "Invalid email or password."
            )
            st.error(f"Login failed: {error_msg}")

    if forgot:
        clean_email = email.strip().lower()
        allowed_email = st.secrets["ALLOWED_CLIENT_EMAIL"].strip().lower()
        if not clean_email:
            st.warning("Please enter your email address above first.")
        elif clean_email != allowed_email:
            st.error(
                "Access Denied: This email is not authorized for this dashboard."
            )
        else:
            reset_res = send_password_reset(clean_email)
            if "email" in reset_res:
                st.success(
                    f"Password reset link sent to {clean_email}. Please check your inbox and spam folder."
                )
            else:
                st.error(
                    "Could not send reset email. Verify the email exists in Firebase."
                )

    # Stop the rest of app.py from loading until logged in
    st.stop()
