from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st

load_dotenv()

gem_model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

st.title("ASK_GURU")
st.markdown("I am here to help you with your queries.")

#session state (to store the conversation history)
#"messages" is the key in the session state that will hold the list of messages in the conversation.
# Each message is a dictionary with "role" (either "user" or "AI") and "content" (the text of the message).

if "messages" not in st.session_state:
    st.session_state.messages=[]

# if loop helps to initialize the "messages" key in the session state with an empty list if it doesn't already exist.
# This ensures that we have a place to store the conversation history as the user interacts with the chatbot.

for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)
# The for loop iterates through the list of messages stored in the session state and displays each message in the chat interface using st.chat_message. 
# The role of the message (either "user" or "AI") determines how the message is displayed, 
# and the content is shown as markdown text.

query =st.chat_input("Ask me anything!")

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    # The if statement checks if the user has entered a query in the chat input. If a query is present, 
    # it appends the user's message to the session state messages list with the role "user".
    st.chat_message("USER").markdown(query)
    # After appending the user's message to the session state, 
    # it displays the user's message in the chat interface using st.chat_message with the role "USER".
    result = gem_model.invoke(query)
    st.chat_message("AI").markdown(result.content)
    st.session_state.messages.append({"role": "AI", "content": result.content})
    # The result from the model is then displayed in the chat interface with the role "AI",
    # and the AI's response is also appended to the session state messages list with the role
    # "AI". This allows the conversation history to be maintained and displayed correctly as the user interacts with the chatbot.
