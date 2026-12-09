# 🎥 AI Video Assistant

An AI-powered Video Assistant built using **Generative AI and Retrieval-Augmented Generation (RAG)** that allows users to interact with video content through natural language questions and receive context-aware answers.

## 🚀 Overview

The AI Video Assistant makes it easier to understand and explore video content without watching the entire video repeatedly.

Users can provide video content and ask questions about it. The system processes the available video information, retrieves relevant context, and uses a Large Language Model (LLM) to generate meaningful answers.

## ✨ Features

- **Video-Based Question Answering:** Ask questions about video content.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant information before generating answers.
- **Context-Aware Responses:** Generates answers based on the provided video context.
- **Natural Language Interaction:** Interact with video content using simple questions.
- **LLM Integration:** Uses Large Language Models to generate intelligent responses.

## 🛠️ Technologies Used

- Python
- Generative AI
- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- LangChain
- Vector Embeddings
- Vector Database

## ⚙️ How It Works

1. **Video Input:** The user provides video content.
2. **Content Processing:** Relevant information is extracted from the video.
3. **Text Processing:** Extracted information is divided into smaller chunks.
4. **Embedding Generation:** Text chunks are converted into vector embeddings.
5. **Retrieval:** Relevant information is retrieved based on the user's question.
6. **Answer Generation:** The LLM uses the retrieved context to generate an answer.

## 📂 Project Structure

```text
AI-Video-Assistant/
│
├── main.py
├── requirements.txt
├── .env.example
├── README.md
└── other project files
```

*Note: Update this structure according to your actual project files.*

## 🔑 Environment Variables

Create a `.env` file and add the required API keys:

```env
GROQ_API_KEY=your_groq_api_key
```

Add other API keys if your project requires them.

## ▶️ Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/amitgupta-23-coder/AI-Video-Assistant.git
```

**2. Navigate to the project directory**

```bash
cd AI-Video-Assistant
```

**3. Create a virtual environment**

```bash
uv venv
```

**4. Activate the environment (Windows)**

```bash
.venv\Scripts\activate
```

**5. Install dependencies**

```bash
uv sync
```

Alternatively, if using requirements.txt:

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
streamlit run app.py
```

Replace `app.py` with your actual entry-point filename if different.

## 🎯 Learning Outcomes

- Understanding practical RAG implementation.
- Working with LLMs and embeddings.
- Building AI-powered applications.
- Understanding information retrieval and context-based generation.
- Integrating Generative AI into real-world applications.

## 👨‍💻 Author

**Amit Gupta**

- GitHub: [amitgupta-23-coder](https://github.com/amitgupta-23-coder)
- LinkedIn: [Amit Gupta](https://www.linkedin.com/in/amit-gupta-821202376/)
- LeetCode: [amit_gupta23](https://leetcode.com/u/amit_gupta23/)

---

⭐ If you find this project interesting, consider giving it a star!