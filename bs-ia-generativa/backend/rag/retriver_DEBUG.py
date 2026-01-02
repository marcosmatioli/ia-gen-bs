# retriever.py
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from pathlib import Path
import sys

# Caminhos
current_dir = Path(__file__).parent
CHROMA_PATH = current_dir.parent / "chroma_db"

print(f"📁 ChromaDB: {CHROMA_PATH}", file=sys.stderr)

if not CHROMA_PATH.exists():
    print("❌ ChromaDB não encontrado!", file=sys.stderr)
    db = None
else:
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    db = Chroma(
        persist_directory=str(CHROMA_PATH),
        embedding_function=embeddings,
        collection_name="bradesco_docs"
    )


# 🔎 DEBUG: ver score
def retrieve_context_with_score(question: str, k: int = 4):
    if db is None:
        print("DB não inicializado", file=sys.stderr)
        return []

    results = db.similarity_search_with_score(question, k=k)

    print("\n🔎 DEBUG RAG =========================", file=sys.stderr)
    for i, (doc, score) in enumerate(results, 1):
        print(f"[{i}] Score: {score:.4f}", file=sys.stderr)
        print(doc.page_content[:200], file=sys.stderr)
        print("-" * 50, file=sys.stderr)

    return results


# 🔥 FUNÇÃO USADA PELO BACKEND (com threshold)
def retrieve_context(question: str, k: int = 4, threshold: float = 0.40) -> str:
    if db is None:
        return ""

    results = db.similarity_search_with_score(question, k=k)

    filtered = [
        doc.page_content
        for doc, score in results
        if score <= threshold
    ]

    return "\n\n".join(filtered)

if __name__ == "__main__":
    question = "o que é seguro de vida?"
    retrieve_context_with_score(question)
