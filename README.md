# Jarvis - AI Voice Assistant

A Python-based personal voice assistant that combines voice commands, a **local Large Language Model (LLM)**, and **Retrieval-Augmented Generation (RAG)** for answering questions from PDF documents.

## Features

- **Voice Recognition:** Accepts voice commands using SpeechRecognition.
- **Text-to-Speech:** Responds through voice using pyttsx3.
- **Local AI Assistant:** Uses Ollama with the Qwen 2.5 3B model to generate AI responses locally.
- **PDF Question Answering (RAG):** Retrieves relevant information from PDF and text documents in the knowledge base.
- **Embeddings:** Uses the EmbeddingGemma model to convert text into embeddings for semantic search.
- **Web Search and Information:** Supports information lookup and opening websites.
- **Voice Commands:** Supports common assistant tasks such as checking the time and opening websites.

## Technologies Used

- Python
- Ollama
- Qwen 2.5 3B
- EmbeddingGemma
- Retrieval-Augmented Generation (RAG)
- SpeechRecognition
- pyttsx3
- NumPy
- PyPDF

## How RAG Works in This Project

1. The application reads PDF and text documents from the `knowledge_base` folder.
2. The document text is divided into smaller chunks.
3. EmbeddingGemma converts the chunks into vector embeddings.
4. When a question is asked, the application compares the question embedding with document embeddings.
5. The most relevant chunks are retrieved.
6. The retrieved context is passed to Qwen 2.5 3B through Ollama to generate an answer.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Nikhilnp21/Jarvis-AI-Voice-Assistant.git
cd Jarvis-AI-Voice-Assistant
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download and install Ollama from:

https://ollama.com/

### 5. Download the required models

Open a terminal and run:

```bash
ollama pull qwen2.5:3b
ollama pull embeddinggemma
```

Make sure the Ollama application is running before starting Jarvis.

### 6. Add your documents

Create a folder named `knowledge_base` in the project directory and place your PDF or text files inside it.

### 7. Run the assistant

```bash
python Jarvis.py
```

## Project Structure

```text
Jarvis-AI-Voice-Assistant/
│
├── Jarvis.py
├── requirements.txt
├── README.md
└── knowledge_base/
    └── Your PDF or TXT files
```

## Important Notes

- The Qwen 2.5 3B and EmbeddingGemma models run locally through Ollama after they have been downloaded.
- Voice recognition using Google's speech recognition service requires an internet connection.
- Web-related features also require an internet connection.
- The quality of PDF answers depends on the text extracted from the documents and the relevance of the retrieved chunks.
- Model performance depends on the computer's available hardware.

## Future Improvements

- Improve PDF text extraction and retrieval accuracy.
- Add support for more document formats.
- Improve voice recognition and error handling.
- Add more useful voice-controlled tools.

## Author

**Nikhil Patel**

- GitHub: https://github.com/Nikhilnp21
- LinkedIn: https://www.linkedin.com/in/nikhil-patel-2108np
