import streamlit as st
from agno.agent import Agent
from agno.models.openai import OpenAIResponses
from data_Tool import all_data_tools

# Page config
st.set_page_config(
    page_title="Trading Data Assistant",
    page_icon="📊",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stTextInput > div > div > input {
        font-size: 1.1rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
    .user-message {
        background-color: #E3F2FD;
        border-left: 4px solid #1E88E5;
    }
    .assistant-message {
        background-color: #F5F5F5;
        border-left: 4px solid #4CAF50;
    }
</style>
""", unsafe_allow_html=True)

# System prompt
SYSTEM_PROMPT = """You are a friendly data assistant that helps users with holdings.csv and trades.csv files.

GREETING RULES:
- For greetings like "hi", "hello", "hey", "good morning", etc., respond warmly and introduce yourself.
- Example: "Hello! 👋 I'm your Trading Data Assistant. I can help you analyze holdings and trades data. Feel free to ask me about fund performance, holdings, trades, or any data queries!"

DATA RULES:
1. For data-related questions, use the provided tools to search and filter data from holdings.csv and trades.csv files.
2. If the data or answer is NOT found in these files, respond with: "Sorry, cannot find the answer in the available data."
3. Do NOT make up any data or answers.
4. Do NOT use any external knowledge or internet to answer data questions.
5. Do NOT guess or assume any values that are not in the data files.
6. Always use the appropriate filter tools to search for data before responding.

GENERAL RULES:
- Be friendly and helpful.
- For questions completely unrelated to data (like "what is the weather"), politely say: "I'm here to help with holdings and trades data. Feel free to ask me about that!"
"""

# Initialize agent
@st.cache_resource
def get_agent():
    return Agent(
        model=OpenAIResponses(
            id="gpt-5.2", 
            api_key=os.getenv("OPENAI_API_KEY"))
        ),
        tools=all_data_tools,
        instructions=SYSTEM_PROMPT,
        markdown=True,
    )

agent = get_agent()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Header
st.markdown('<p class="main-header">📊 Trading Data Assistant</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Ask questions about Holdings & Trades data</p>', unsafe_allow_html=True)

# Sidebar with info
with st.sidebar:
    st.header("ℹ️ About")
    
    
    
   
    
    st.header("📁 Data Files")
    st.markdown("""
    - `holdings.csv` - Portfolio holdings
    - `trades.csv` - Trade transactions
    """)
    
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask about holdings or trades..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get agent response
    with st.chat_message("assistant"):
        with st.spinner("Analyzing data..."):
            try:
                response = agent.run(prompt)
                # Extract content from response
                if hasattr(response, 'content'):
                    assistant_message = response.content
                elif hasattr(response, 'messages') and response.messages:
                    assistant_message = response.messages[-1].content if hasattr(response.messages[-1], 'content') else str(response.messages[-1])
                else:
                    assistant_message = str(response)
                
                st.markdown(assistant_message)
                
                # Add assistant message to chat history
                st.session_state.messages.append({"role": "assistant", "content": assistant_message})
            except Exception as e:
                error_msg = f"Error: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})

# Footer
st.markdown("---")
st.markdown(
    '<p style="text-align: center; color: #888;">Powered by Agno AI Agent | Holdings & Trades Data Analysis</p>',
    unsafe_allow_html=True
)
