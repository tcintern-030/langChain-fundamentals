# LangChain Starter with Google Gemini

A beginner-friendly collection of **LangChain** examples using the **Google Gemini API**. This repository demonstrates the fundamentals of working with LangChain, including prompt templates, chains, and Gemini model integration.

## Features

- Connect LangChain with the Google Gemini API
- Use environment variables to securely manage API keys
- Create and use `PromptTemplate`
- Build simple LangChain pipelines
- Learn the LangChain Expression Language (LCEL)
- Beginner-friendly and well-commented code

## Tech Stack

- Python
- LangChain
- Google Gemini API
- python-dotenv

## Project Structure

```
LangChain-Starter/
│
├── .env                # Create this file (not included in the repository)
├── README.md
└── Python files
```

## Prerequisites

Before running the project, make sure you have:

- Python 3.10 or later
- A Google Gemini API Key

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/langchain-starter.git
cd langchain-starter
```

### 2. Create a virtual environment (Recommended)

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install the required packages

Install the required libraries manually:

```bash
pip install langchain
pip install langchain-core
pip install langchain-google-genai
pip install python-dotenv
```

Or install them in a single command:

```bash
pip install langchain langchain-core langchain-google-genai python-dotenv
```

## Configure the Environment Variables

The `.env` file is **not included** in this repository for security reasons.

Create a file named `.env` in the project root and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace `your_gemini_api_key_here` with your actual Google Gemini API key.

## How to Run

Run any Python file using:

```bash
python filename.py
```

For example:

```bash
python app.py
```

## Topics Covered

- Prompt Templates
- Chat Models
- LCEL (`|` Operator)
- Basic Chains
- Prompt Chaining
- Google Gemini Integration

## Important Notes

- The `.env` file is intentionally **excluded** from this repository to keep API keys secure.
- Never commit your API keys or other sensitive credentials to GitHub.
- Make sure your `.gitignore` file contains:

```gitignore
.env
venv/
__pycache__/
```

## Future Improvements

- Output Parsers
- Sequential Chains
- Memory
- RAG (Retrieval-Augmented Generation)
- Agents
- Tools
- Chat History
- Vector Databases

## License

This project is intended for learning and educational purposes.

---

**Developed by Ahmad Mustafa** as a learning project to explore **LangChain** and the **Google Gemini API**.