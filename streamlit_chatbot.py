import streamlit as st
import asyncio
import importlib.util
import sys
import os

# Import from osint-agent.py (hyphenated filename)
spec = importlib.util.spec_from_file_location("osint_agent", os.path.join(os.path.dirname(__file__), "osint-agent.py"))
osint_agent_module = importlib.util.module_from_spec(spec)
sys.modules["osint_agent"] = osint_agent_module
spec.loader.exec_module(osint_agent_module)

osint_research_agent = osint_agent_module.osint_research_agent

st.set_page_config(
    page_title="OSINT Deep Agent Chatbot",
    page_icon="🕵️",
    layout="wide"
)

st.title("🕵️ OSINT Deep Agent Chatbot")
st.markdown("Ask me to research any company and I'll provide comprehensive OSINT analysis!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("Research a company (e.g., 'Research Tesla')"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        with st.spinner("Researching... This may take a few minutes for comprehensive analysis."):
            try:
                # Process with the OSINT agent
                response = asyncio.run(osint_research_agent.ainvoke({"messages": [{"role": "user", "content": prompt}]}))
                
                # Extract the response content
                if hasattr(response, 'content'):
                    agent_response = response.content
                elif isinstance(response, dict) and 'content' in response:
                    agent_response = response['content']
                elif isinstance(response, dict) and 'messages' in response:
                    # Handle the messages array properly
                    messages = response['messages']
                    if messages and len(messages) > 0:
                        last_message = messages[-1]
                        if hasattr(last_message, 'content'):
                            agent_response = last_message.content
                        elif isinstance(last_message, dict) and 'content' in last_message:
                            agent_response = last_message['content']
                        else:
                            agent_response = str(last_message)
                    else:
                        agent_response = "No response generated"
                else:
                    agent_response = str(response)
                
                st.markdown(agent_response)
                
            except Exception as e:
                error_msg = f"Sorry, I encountered an error: {str(e)}"
                st.error(error_msg)
                agent_response = error_msg
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": agent_response})

# Sidebar with information
with st.sidebar:
    st.header("About OSINT Deep Agent")
    st.markdown("""
    This chatbot uses a sophisticated multi-agent system to conduct comprehensive 
    Open-Source Intelligence (OSINT) research on companies.
    
    **Capabilities:**
    - Company Information & Background
    - Digital Footprint Analysis  
    - Business Intelligence
    - Social Media Presence
    - Technical Security Assessment
    - Legal & Regulatory Analysis
    - And much more!
    
    **Example queries:**
    - "Research Tesla"
    - "Analyze Microsoft's digital footprint"
    - "Investigate Apple Inc."
    """)
    
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.experimental_rerun()
    
    st.markdown("---")
    st.caption("Powered by NVIDIA AI and Exa Search")