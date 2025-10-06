import streamlit as st
from agent_players import AgentFactory
# st.set_page_config(page_title="Main Page")
st.title("🧭 ModuStack Agentic System Prototype")
st.write("Welcome to the ModuStack Agentic System Prototype. This application demonstrates the capabilities of modular AI agents working together to achieve complex tasks.")

st.markdown("")
st.markdown("")
st.markdown("")
st.markdown("")
st.markdown("")
column1, column2, column3 = st.columns([1,6,1])
with column2:
    button = st.button("Start ➡️")
    if button:
        st.switch_page("pages/login.py")

        # Set the default page configuration
    st.set_page_config( 
        page_title="ModuStack Home",
        page_icon="🧭",
        initial_sidebar_state="collapsed"
    )
# st.title(f"🧭 {application_name}")
# aagent_factory = AgentFactory()
# print("Available Agents:", aagent_factory.get_registered_types())

