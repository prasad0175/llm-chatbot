Local LLM chatbot

A simple command line LLM chatbot  build with python and ollama.

This project demonstrates how to develop a basic LLM powered chatbot with conversation memory.

Features
- Local LLM Integration: Communicates with the locally running LLM g ollama
- Conversation Memory: Maintains a conversation history during a session
- Context Awareness: uses previous meesages to answer followup questions.
- Error handling: Handles connection errors
- Delete conversation memory: /clear option helps to clear the conversation memory
- Exit command : Allows users to  terminate the chatbot using exit.


Technology used
Python 
ollama
llama3.2

1.Download ollama from 
https://ollama.com/download

2.Download the LLM
open you terminal and run 
ollama run llama3.2:1b

3.Install the Python Ollama Library
pip install ollama

4.clone the repository
git clone repository_url

5.Run the Application 
Execute the following command from the project directory
Python chatbot.py