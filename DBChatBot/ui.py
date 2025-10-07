import streamlit as st
from core import execute_workflow

st.set_page_config(page_title="SQL Chatbot", page_icon=":guardsman:", layout="wide")
st.title("SQL Chatbot")
# st.write("Ask questions about your SQL database")
# user_input = st.text_input("How can I help you today?")
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# st.write("Ask questions about your SQL database")
user_input = st.chat_input("How can I help you today?")

# def user_intput():
#     return user_input

if user_input:
    # Display user message in chat window
    with st.chat_message("user"):
        st.markdown(user_input)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    response = execute_workflow(user_input)
    st.chat_message("assistant").markdown(response)
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})

