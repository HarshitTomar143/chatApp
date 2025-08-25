import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
load_dotenv()

# Langsmith Tracking 

os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY") 
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = "Simple Chat App with Groq"
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

# Defining the prompt template

prompt= ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that helps people find information."),
    ("user", "Question:{question}")
])

def generate_response(question,api_key, llm, temperature):
    llm = ChatGroq(model= llm)
    output_parser = StrOutputParser()
    chain = prompt | llm | output_parser
    answer = chain.invoke({"question": question})
    return answer


#Title of the app
st.title("Chat with Groq LLM")
    
# Sidebar for setting and model selection
st.sidebar.title("Settings")
api_key = st.sidebar.text_input("Enter your Groq API Key", type="password")   

#Dropdown for model selection
llm = st.sidebar.selectbox("Select Model", ["openai/gpt-oss-120b", "meta-llama/llama-4-scout-17b-16e-instruct", "moonshotai/kimi-k2-instruct"])
temperature = st.sidebar.slider("Select Temperature", 0.0, 1.0, 0.7, 0.1)

# Main interface for chat
st.write("Go ahead and ask a question!")
user_input = st.text_input("You: ")

if user_input:
    response= generate_response(user_input, api_key, llm, temperature)
    st.write(response)
else:
    st.write("Please enter a question to get a response.")