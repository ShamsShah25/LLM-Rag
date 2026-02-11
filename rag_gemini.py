from flask import Flask, request, jsonify
from flask_cors import CORS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
import google.genai as genai

# Your Gemini API Key
API_KEY = "YOUR_GEMINI_API_KEY"
client = genai.Client(api_key=API_KEY)

# Load data
with open(r"C:\Users\shams\Desktop\data.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Split text into chunks
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_text(text)

# Create embeddings
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
db = FAISS.from_texts(chunks, embeddings)

# Initialize Flask app
app = Flask(__name__)
CORS(app) 

@app.route("/ask", methods=["POST"])
def ask():
    query = request.json.get("query", "")
    docs = db.similarity_search(query, k=3)
    context = "\n".join([doc.page_content for doc in docs])

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Answer using this context:\n{context}\n\nQuestion: {query}"
    )
    return jsonify({"answer": response.text})

if __name__ == "__main__":
    app.run(debug=True)
