from PyPDF2 import PdfReader
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
from openai import OpenAI
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # dummy key
)


def build_vector_db_from_pdf(pdf_path):
    
# create reader object
    reader = PdfReader(pdf_path)

    text = ""

# extract text from all pages
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:          # safety check
            text += extracted +"\n"
# STEP 5: SPLIT TEXT INTO CHUNKS

# assume `text` already contains extracted PDF text

# 1. split text into lines
    lines = text.split("\n")

# 2. create empty list to store chunks
    chunks = []

    chunk_size = 5   # number of lines per chunk
    current_chunk = []

# 3. group lines into chunks
    for line in lines:
        if line.strip():                 # ignore empty lines
            current_chunk.append(line)

            if len(current_chunk) == chunk_size:
                chunks.append("\n".join(current_chunk))
                current_chunk = []

# 4. add remaining lines (if any)
    if current_chunk:
        chunks.append("\n".join(current_chunk))

# 5. print chunks to verify
    embeddings = embedding_model.encode(chunks)
    
# FAISS needs float32
    embedding_dim = embeddings.shape[1]
    embeddings = np.array(embeddings).astype("float32")

# Create index (L2 = cosine-like similarity)
    index = faiss.IndexFlatL2(embedding_dim)

# Add embeddings to the index
    index.add(embeddings)

    return index, chunks
# embed the question
def get_answer_from_notes(question, index, chunks):
    question_embedding = embedding_model.encode([question]).astype("float32")

    D, I = index.search(question_embedding, k=1)
    best_chunk = chunks[I[0][0]]

    prompt = f"""
Answer the question using ONLY the context below.
If the answer is not in the context, say "Not found in the notes".

Context:
{best_chunk}

Question:
{question}
"""

    response = client.chat.completions.create(
    model="llama3.1",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt}
    ]
)

    return response.choices[0].message.content