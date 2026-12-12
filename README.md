# Python Assistant Chatbot

## Project Structure

```text
conversation-chatbot/
├── .gitignore
├── README.md
├── app.py
├── requirements.txt
├── docs/
│   └── images/
│       ├── request-workflow.svg
│       └── system-architecture.svg
└── data/
    └── chat_history.json
```

`app.py` stays at the project root so Streamlit deployment platforms can use it
as the application entry point. `data/chat_history.json` contains the existing
saved conversation; chats created in the app can be downloaded from the sidebar.

## Project Name

**AI-Powered Python Learning Assistant**

An interactive chatbot that helps users learn Python through simple explanations and practical examples.

## Problem Statement

Beginners learning Python often need quick, clear explanations and examples outside a classroom or tutorial. The project provides a simple conversational interface that answers Python-related questions and keeps the conversation context available during the session.

## Technologies Used

- **Python** - Application logic
- **Streamlit** - Web interface and chat components
- **Groq API** - Fast AI model inference
- **OpenAI Python SDK** - Groq API-compatible chat integration
- **Git and GitHub** - Source control and project sharing

## Architecture / Workflow

### System Architecture Diagram

![System architecture diagram](docs/images/system-architecture.svg)

The conversation is kept in Streamlit session state while the session is active.
The app does not persist conversations to a server-side database.

### Request Workflow Diagram

![Request workflow diagram](docs/images/request-workflow.svg)

## Key Features

- Password-protected Groq API key input
- Real-time conversational Python assistance
- Session-based chat history
- Simple and beginner-friendly responses
- Clear chat option
- Download chat conversation as JSON
- Responsive Streamlit interface
- Simple system prompt limited to useful Python guidance

## Your Contribution

- Designed the project structure and user workflow
- Converted the chatbot from terminal interaction to a web interface
- Integrated Groq-compatible API access using the OpenAI SDK
- Implemented Streamlit session-state conversation management
- Added secure API key input and chat controls
- Added JSON export functionality
- Prepared the project for a local or platform deployment

## Challenges Faced

- Handling API authentication securely without hardcoding the key
- Maintaining conversation context across Streamlit reruns
- Formatting model responses in a clean chat interface
- Catching API and network errors without exposing technical details
- Keeping the interface simple while providing useful controls

## Outcomes / Result

The project provides a working AI-powered Python learning chatbot through a simple web interface. It demonstrates practical skills in Python, API integration, prompt design, session-state handling, and Streamlit application development.

## Future Enhancements

- Add conversation export in text and Markdown formats
- Store chat history securely in a database
- Add role-based model selection
- Add code syntax highlighting and copy actions
- Add usage limits and API-key validation
- Add a searchable learning-topic library
- Deploy the application to Streamlit Community Cloud or Hugging Face
- Add automated tests for chat and interface behavior

## Run Locally

Install the dependencies:

```powershell
py -m pip install -r requirements.txt
```

Start the application:

```powershell
py -m streamlit run app.py
```

Open the local Streamlit URL, enter a valid Groq API key in the sidebar, and begin chatting.

## Deploy to GitHub and Streamlit Community Cloud

1. Create an empty repository on GitHub.
2. From this project folder, connect and push the project:

   ```powershell
   git remote add origin https://github.com/<your-username>/<your-repository>.git
   git add .
   git commit -m "Prepare chatbot for deployment"
   git push -u origin main
   ```

   If `origin` is already configured, skip the `git remote add` command.
3. In Streamlit Community Cloud, choose **Create app** and select the GitHub
   repository, branch, and `app.py` as the main file.
4. Open the app's **Settings > Secrets** and add your Groq API key:

   ```toml
   GROQ_API_KEY = "your_groq_api_key"
   ```

5. Deploy or restart the app. Keep the key in Streamlit Secrets; do not commit
   it to GitHub.
