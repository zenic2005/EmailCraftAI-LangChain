# ✉️ EmailCraft AI — AI Email Generator

EmailCraft AI is an AI-powered email generation application built using Python, LangChain, Ollama and Streamlit. It helps users generate professional, academic and personal emails based on their requirements, preferred writing tone, length and language.

The application uses a locally running Llama 3.2 language model without requiring paid API services.

## 🚀 Features

- AI-powered personalized email generation
- Multiple email categories
- Customizable writing tone and email length
- Multilingual generation — English, Hindi and Gujarati
- Automatic subject line, greeting, body and closing generation
- Advanced dark-themed Streamlit interface
- Editable generated emails
- Email regeneration functionality
- Word and character count analytics
- Email generation history within the current session
- Download generated emails as TXT files
- Input validation and exception handling
- Local LLM inference using Ollama

## 📧 Supported Email Types

- Internship Application
- Job Application
- Leave Application
- Follow-up Email
- Meeting Request
- Apology Email
- Complaint Email
- Thank-you Email
- General Email

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangChain | LLM orchestration |
| Ollama | Local LLM inference |
| Llama 3.2 1B | Language model |
| Streamlit | Frontend development |
| HTML and CSS | Custom UI styling |
| LCEL | LangChain pipeline construction |

## 🧠 LangChain Concepts Used

- ChatOllama
- PromptTemplate
- Dynamic prompt variables
- StrOutputParser
- LangChain Expression Language (LCEL)
- RunnableSequence
- Chain invocation

## ⚙️ Project Architecture

```text
User Input (Streamlit)
        ↓
Input Validation
        ↓
Dynamic PromptTemplate
        ↓
ChatOllama (Llama 3.2)
        ↓
StrOutputParser
        ↓
Generated Email
        ↓
Edit, Regenerate or Download
```

## 📂 Project Structure

```text
EmailCraftAI/
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── email_generator.py
├── requirements.txt
├── .gitignore
└── README.md
```

- `app.py` — Advanced Streamlit user interface
- `email_generator.py` — LangChain model, prompt template and email generation chain
- `config.toml` — Streamlit theme configuration
- `requirements.txt` — Project dependencies
- `.gitignore` — Excludes unnecessary and sensitive files
- `README.md` — Project documentation

## 💻 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/zenic2005/EmailCraftAI-LangChain.git
cd EmailCraftAI-LangChain
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download and install Ollama from:

https://ollama.com/download

### 5. Download the language model

```bash
ollama pull llama3.2:1b
```

Make sure Ollama is running before launching the application.

### 6. Run the application

```bash
streamlit run app.py
```

## 📖 How to Use

1. Launch the Streamlit application.
2. Enter the sender name and recipient.
3. Select the email type.
4. Enter the purpose of the email.
5. Provide additional information if required.
6. Select the preferred tone, length and language.
7. Click Generate Email.
8. Review and edit the generated email.
9. Download the email or regenerate it if required.
10. View previously generated emails in the Email History tab.

## 🎯 Learning Objectives

This project was developed to gain practical experience in:

- Integrating local language models with LangChain.
- Creating dynamic prompts with multiple input variables.
- Building LLM pipelines using LCEL.
- Processing LLM responses using output parsers.
- Integrating LangChain with Streamlit.
- Managing application state using Streamlit session state.
- Designing interactive Generative AI applications.
- Handling user inputs and model-related exceptions.

## ⚠️ Limitations

- Ollama must be installed and running locally.
- Email quality depends on the selected language model.
- Smaller language models may struggle with multilingual generation and complex instructions.
- Generated emails should be reviewed before sending.
- Email history is temporary and stored using Streamlit session state.
- The application generates email drafts but does not send emails automatically.

## 🔮 Future Enhancements

- AI-powered email reply generation
- Grammar and spelling correction
- Existing email rewriting and improvement
- Multiple email variations
- Permanent email history using a database
- Gmail integration
- Personalized email templates
- Support for multiple language models
- Email translation functionality

## 👨‍💻 Author

**Zenic Tandel**

Developed as part of my Generative AI and LangChain learning journey.

GitHub: https://github.com/zenic2005