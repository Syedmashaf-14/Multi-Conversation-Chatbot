import streamlit as st
from langchain_openrouter import ChatOpenRouter
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv

# Load environment variables (ensure your .env has OPENROUTER_API_KEY)
load_dotenv()

# Configure the Streamlit page
st.set_page_config(page_title="OpenRouter Chatbot", page_icon="🤖")
st.title("LangChain & OpenRouter Chat")

# Initialize the LLM
chatbot = ChatOpenRouter(
    model="openai/gpt-4.1-mini", 
    max_tokens=200, 
    temperature=0.3
)

# Initialize session state to store the conversation history
if "chatbot_history" not in st.session_state:
    st.session_state.chatbot_history = [
        SystemMessage(content="You are a helpful assistant.")
    ]

# Render previous messages in the UI (skipping the SystemMessage)
for msg in st.session_state.chatbot_history:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.markdown(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(msg.content)

# Capture user input from the chat box
if user_input := st.chat_input("Type your message here..."):
    
    # 1. Display user's message in the UI immediately
    with st.chat_message("user"):
        st.markdown(user_input)
        
    # 2. Append user's message to the session state history
    st.session_state.chatbot_history.append(HumanMessage(content=user_input))
    
    # 3. Generate and display the AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            llm_response = chatbot.invoke(st.session_state.chatbot_history)
            st.markdown(llm_response.content)
            
    # 4. Append AI's response to the session state history
    st.session_state.chatbot_history.append(AIMessage(content=llm_response.content))