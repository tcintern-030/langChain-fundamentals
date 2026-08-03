Here is a professional README for your project.

# LangChain + LangSmith Demo

A beginner-friendly project demonstrating how to build a simple AI application using **LangChain**, **Google Gemini**, and **LangSmith**. The application uses prompt templates, executes requests through an LCEL (LangChain Expression Language) chain, and enables LangSmith tracing to monitor prompts, responses, and execution flow.

## Features

* Uses **Google Gemini** as the Large Language Model (LLM)
* Implements **Prompt Templates** for structured prompting
* Builds workflows using **LangChain Expression Language (LCEL)**
* Generates a simple explanation of a given topic
* Summarizes the generated explanation
* Enables **LangSmith Tracing**
* Records prompts, responses, execution time, and model interactions
* Visualizes the complete execution flow in the LangSmith dashboard

## Project Workflow

1. User provides a topic.
2. A Prompt Template generates an explanation request.
3. The prompt is sent to the Gemini model through an LCEL chain.
4. The generated explanation is returned.
5. A second Prompt Template summarizes the explanation.
6. LangSmith traces every step of the workflow automatically.

## Technologies Used

* Python
* LangChain
* LangChain Expression Language (LCEL)
* Google Gemini API
* LangSmith
* python-dotenv

## Project Structure

```text
.
├── main.py
├── .env                 # Create this file locally (not committed)
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd <repository-folder>
```

Install the required packages:

```bash
pip install langchain
pip install langchain-google-genai
pip install langsmith
pip install python-dotenv
```

Or install everything together:

```bash
pip install langchain langchain-google-genai langsmith python-dotenv
```

## Environment Variables

Create a `.env` file in the project root and add:

```env
GEMINI_API_KEY=your_gemini_api_key
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_TRACING=true
LANGSMITH_PROJECT=Simple-LangChain-Demo
```

> **Note:** The `.env` file is intentionally **not committed** to the repository for security reasons.

## Running the Project

```bash
python main.py
```

## LangSmith Integration

This project demonstrates automatic tracing with LangSmith.

Each execution records:

* Prompt templates
* Formatted prompts
* Model responses
* Execution flow
* Execution time
* Token usage (when available)
* Errors (if any)

Open your LangSmith dashboard to inspect each run and understand how your LangChain application executes step by step.

## Learning Objectives

This project demonstrates:

* Prompt engineering with LangChain
* Using Google Gemini with LangChain
* Building LCEL chains
* Chaining multiple prompts together
* Observing application execution using LangSmith
* AI application debugging through tracing

## Future Improvements

* Add conversational memory
* Build a chatbot interface
* Introduce output parsers
* Add document loaders
* Implement Retrieval-Augmented Generation (RAG)
* Extend the workflow using LangGraph

## Developed By

**Ahmad Mustafa**

Developed as a learning project to demonstrate LangChain workflows, Google Gemini integration, LCEL chains, and LangSmith tracing.
