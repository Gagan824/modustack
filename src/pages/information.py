import streamlit as st
import logging
from database_operations.fetch_data import FetchDB

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()
    ]
)

db_fetcher = FetchDB()

def main():
    if st.session_state.get('logged_in', False):
        st.title("Information Page")

        col_1, col_2, col_3 = st.columns([1,10,3])
        
        with col_2:
            application_name = st.text_input('Please provide application name')
            brief_description = st.text_area('Brief Description of your application')
            application_type = st.selectbox('Select Application Type', db_fetcher.get_application_types())

            rag_to_be_used = st.selectbox('Select RAG to be used', [None, 'Pinecone', 'Chroma', 'FAISS'])
            url = ''
            uploaded_folder = None
            
            if rag_to_be_used is not None:          

                st.markdown("")
                st.write("Please provide data source information")
                url = st.text_input('URL')

                uploaded_folder = st.file_uploader("Upload your Data folder", type=None, accept_multiple_files=True)
                if uploaded_folder is not None:
                    for file in uploaded_folder:
                        st.write("Uploaded:", file.name)
                st.markdown("")


            max_layers = db_fetcher.get_max_layers()
            number_of_layers = st.slider('Number of layers in your application', 1, max_layers, 0)

            max_applications = db_fetcher.get_max_applications()
            applications_created = db_fetcher.get_application_names() 

            if st.button('Create Application'):
                if len(applications_created) > max_applications:
                    st.error(f"Maximum number of applications ({max_applications}) reached. Cannot create more applications.")
                    
                else:
                    application_object = {
                        application_name: {
                            'brief_description': brief_description,
                            'application_type': application_type,
                            'rag_to_be_used': rag_to_be_used,
                            'url': url,
                            'uploaded_folder': [file.name for file in uploaded_folder] if uploaded_folder else [],
                            'number_of_layers': number_of_layers
                        }
                    }

                    st.success(f"Application '{application_name}' created successfully!")
                    st.session_state['application_object'] = application_object
                    st.session_state['application_created'] = True

    else:
        st.switch_page("pages/login.py")


if __name__ == "__main__":
    main()




        

        


        