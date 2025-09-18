import streamlit as st
import boto3
import uuid
from invoke_agent import invoke_agent

# --- Configuration ---
AGENT_ID = "XOXGSJGXEH"    # Your agent's ID
ALIAS_ID = "PESPBW9AMW"    # The alias ID for your agent
REGION = "us-east-1"       # The AWS region your agent is in

# --- Boto3 Client Initialization ---
@st.cache_resource
def get_bedrock_client():
    """Create a Boto3 client for Amazon Bedrock Agent Runtime."""
    return boto3.client(
        service_name="bedrock-agent-runtime",
        region_name=REGION
    )

bedrock_client = get_bedrock_client()

# --- Streamlit UI ---
st.set_page_config(
    page_title="SnowBot",
    page_icon="❄️"
)
st.title("❄️ SnowBot")
st.write("Let me answer questions based on Snowflake's web documents")

# Initialize session state for session_id and messages if they don't exist
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
    
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display the chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input from the chat input box
if prompt := st.chat_input("What would you like to ask?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = invoke_agent(
                client=bedrock_client,
                agent_id=AGENT_ID,
                alias_id=ALIAS_ID,
                prompt=prompt,
                session_id=st.session_state.session_id
            )
            st.markdown(response)
    
    # Add the agent's response to the chat history
    st.session_state.messages.append({"role": "assistant", "content": response})