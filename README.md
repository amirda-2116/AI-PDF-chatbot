# 📄 AI PDF Chatbot

An AI-powered chatbot that enables users to upload PDF documents and ask questions in natural language. The application extracts text from uploaded PDFs, performs semantic search using vector embeddings, and generates context-aware answers using a locally hosted Llama 3.1 model through Ollama.



FEATURES:

-  Upload PDF documents
-  Ask questions about the uploaded PDF
-  AI-generated context-aware responses
-  Semantic search using FAISS
-  Automatic text extraction from PDFs
-  Retrieval-Augmented Generation (RAG)
-  Interactive Streamlit interface
-  Runs completely locally using Ollama



TECH STACK:

- Frontend: Streamlit
- Language: Python
- PDF Processing: PyPDF2
- Embeddings: Sentence Transformers (all-MiniLM-L6-v2)
- Vector Database: FAISS
- LLM: Llama 3.1 (Ollama)



HOW IT WORKS: 

1. Upload a PDF document.
2. The application extracts text from every page.
3. The extracted text is split into smaller chunks.
4. Each chunk is converted into vector embeddings using Sentence Transformers.
5. Embeddings are stored in a FAISS vector database.
6. When a user asks a question:
   - The question is converted into an embedding.
   - FAISS retrieves the most relevant text chunk.
   - The retrieved context and question are sent to Llama 3.1 via Ollama.
7. The AI generates an answer based only on the uploaded document.


If you found this project useful, consider giving it a ⭐ on GitHub!
