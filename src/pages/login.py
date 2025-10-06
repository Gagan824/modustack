import streamlit as st
import logging
from database_operations.fetch_data import FetchDB

st.set_page_config(page_title="Login Page")

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()
    ]
)
db_fetcher = FetchDB()

def main():

    if 'logged_in' in st.session_state and st.session_state['logged_in']:
        st.switch_page("pages/information.py")
    
    else:
        st.title("Login Page")
        st.write("This is a placeholder for the login page.")
        logging.info("Login page loaded successfully.")


        user_name = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            credentials = db_fetcher.get_credentials()

            if user_name == credentials[0] and password == credentials[1]:
                st.success("Login successful!")
                logging.info("User logged in successfully.")
                st.session_state['logged_in'] = True

                st.switch_page("pages/information.py")

            else:
                st.error("Invalid username or password.")
                logging.warning("Failed login attempt.")

if __name__ == "__main__":
    main()