import streamlit as st
import logging
from database_operations.fetch_data import FetchDB
from agent_players import AgentFactory
import configparser

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()
    ]
)

db_fetcher = FetchDB()

def get_agents_mappings(available_agents):
    config = configparser.ConfigParser()
    config.read('src/configs/agent_names.config')
    agents_mappings = {}
    for agent in available_agents:
        agents_mappings[agent] = config[agent].get('name', agent)

    return agents_mappings

def main():
    if st.session_state.get('logged_in', False) and st.session_state.get('application_created', False):
        st.title("Configure your Agents")

        agent_factory = AgentFactory()
        agent_mapppings = get_agents_mappings(agent_factory.get_registered_types())

        selected_agent = st.multiselect("Select Agents for your application", agent_mapppings.values())

        llm_options = ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo", "claude-2", "claude-instant-100k", "llama2", "custom"]

        selected_llm = st.selectbox("Select LLM for your agents", llm_options)
        
        st.session_state['application_object']['llm'] = selected_llm
        st.session_state['application_object']['agents'] = selected_agent

        if st.button("Finalize Application Setup"):
            st.success("Application setup finalized!")
            st.switch_page("pages/application_object.py")


if __name__ == "__main__":
    main()
            




        




