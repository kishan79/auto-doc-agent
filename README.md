
<img alt="rele" src="https://github.com/user-attachments/assets/384a8572-6ade-49e3-b09e-261f384b3b5d" />

# Build an AI Agent to Auto-Document and Refactor Code with Python

Check out the codelab: [Click Here](https://stepwik.com/labs/build-an-ai-agent-to-auto-document-and-refactor-code-with-python-Et8Fno)

A minimal web demo using `AI Agent` and `Relevance AI Tool` to create an interface where developers can paste or edit an unstructured Python function (or other code), and the AI will:

- Explain what the code does in plain, easy-to-understand language
- Automatically add proper documentation, such as Python docstrings or JSDoc-style comments
- Suggest a refactored version of the code that is cleaner, more readable, and better structured

## Prerequisites
- Python 3.9+  
- Relevance AI account (Sign up)  
- API key, Project ID, Region from Relevance AI SDK / Integrations  
- A code editor (VS Code, Cursor, etc.) 

## Clone the repo
```bash
git clone https://github.com/kishan79/auto-doc-agent.git
cd auto-doc-agent
```

## Configure the environment
```bash
python -m venv venv
source venv/bin/activate
```

## Install
```bash
pip install -r requirements.txt
```

## Configure .env
Update `.env` file with your credentails:
```bash
RELEVANCE_API_KEY=your_api_key_here
RELEVANCE_REGION=your_project_region_here
RELEVANCE_PROJECT_ID=your_project_id_here
RELEVANCE_TOOL_ID=your_tool_id_here
```

## Develop
Runs the python server
```bash
python main.py
```

## Project Structure
```
/ (auto-doc-agent)
├── .env
├── main.py           # Watcher script
├── README.md
├── requirements.txt
└── src/
    └── calculator.py # Example file to document
```