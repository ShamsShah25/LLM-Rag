# RAG Chatbot with Gemini AI

A **Retrieval-Augmented Generation (RAG)** chatbot using **Google Gemini LLM** with a **Python backend** and a **modern web frontend**.  
It retrieves relevant information from your documents and generates accurate, context-aware answers.

---

## 🔹 Features

- **RAG-powered AI**: Combines document retrieval with generative AI for precise answers.
- **Supports multiple document types**: TXT (can be extended to PDF/DOCX).
- **Professional web interface**: Responsive and modern design.
- **Easy to extend**: Add more data sources or integrate other LLMs.
- **Python 3.14 compatible**: Works on Windows 11, Mac, and Linux.

---

## 📁 Project Structure

rag-gemini/
│
├─ rag_gemini.py # Python backend (Flask API + RAG logic)
├─ data.txt # Example document used by RAG
├─ index.html # Web frontend
├─ README.md # Project documentation
└─ requirements.txt # Python dependencies


---

## ⚡ Installation

1. **Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO
Install Python dependencies

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
requirements.txt should contain:

flask
flask-cors
langchain
langchain-community
google-genai
huggingface-hub
sentence-transformers
faiss-cpu
Set your Gemini API key in rag_gemini.py:

API_KEY = "YOUR_GEMINI_API_KEY"
🚀 Running the Project
Start the backend:

python rag_gemini.py
Open the frontend in your browser:

http://127.0.0.1:5000/
Type a question in the input box and press Enter or Ask.
The AI will retrieve relevant documents and generate an answer using Gemini AI.

🧠 How It Works
Document Loading: Reads data.txt (or your documents).

Text Splitting: Splits documents into manageable chunks using RecursiveCharacterTextSplitter.

Vector Embeddings: Uses HuggingFaceEmbeddings to create semantic vectors.

Similarity Search: Retrieves the top relevant chunks from FAISS.

Answer Generation: Gemini AI generates context-aware answers using the retrieved content.

Frontend Display: Answers are returned via Flask API and displayed in the web UI.

🎨 Web Frontend Features
Responsive design for desktop and mobile.

Clean, modern layout with card-style answer display.

Input works with Enter key or button click.

Professional answer formatting.

📸 Example
Input:

What is RAG?
Output:

RAG stands for Retrieval-Augmented Generation. It combines retrieval of relevant documents with a generative language model to produce context-aware and accurate answers.
⚙️ Extending the Project
Add PDF/DOCX support using PyPDF2 or python-docx.

Multiple documents: Load all files in a folder for a larger knowledge base.

Chat Memory: Save previous queries/responses for a persistent conversation.

Styling: Upgrade frontend with Bootstrap or TailwindCSS for a more dynamic interface.

🔗 References
LangChain Documentation

Google Gemini AI

FAISS Vector Database

HuggingFace Embeddings

📝 License
This project is licensed under the MIT License. See LICENSE file for details.

✨ Contribution
Contributions are welcome! Submit issues, feature requests, or pull requests to improve the project.

📌 Notes
Ensure your Gemini API key is valid.

For large datasets, consider batching chunks for faster retrieval.

Run frontend via Flask server to avoid CORS issues.


---

If you want, I can **make a next-level version with badges, screenshots, and GIF demo** so your GitHub repo looks **professional and attractive**.  

Do you want me to do that next?
