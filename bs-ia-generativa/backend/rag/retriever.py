# retriever.py - SEM langchain_community
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from pathlib import Path
import sys
_retriever = None

# Caminhos
current_dir = Path(__file__).parent
CHROMA_PATH = current_dir.parent / "chroma_db"

print(f"ChromaDB: {CHROMA_PATH}", file=sys.stderr)

if not CHROMA_PATH.exists():
    print("ChromaDB não encontrado!", file=sys.stderr)
    
    def retrieve_context(question: str) -> str:
        return ""
else:
    # Inicializar
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    db = Chroma(
        persist_directory=str(CHROMA_PATH),
        embedding_function=embeddings,
        collection_name="bradesco_docs"
    )
    
    retriever = db.as_retriever(search_kwargs={"k": 4})
    
    def retrieve_context(question: str) -> str:
        try:
            retriever = get_retriever()
            docs = retriever.invoke(question)
            return "\n\n".join(doc.page_content for doc in docs) if docs else ""
        except Exception as e:
            print(f"Erro: {e}", file=sys.stderr)
            return ""

def get_retriever():
    global _retriever
    if _retriever is None:
        embeddings = OllamaEmbeddings(model="nomic-embed-text")
        db = Chroma(
            persist_directory=str(CHROMA_PATH),
            embedding_function=embeddings,
            collection_name="bradesco_docs"
        )
        # Aumente k para buscar mais chunks quando for específico
        _retriever = db.as_retriever(
            search_kwargs={"k": 6}  # Aumentado de 4 para 6
        )
    return _retriever

# Teste
if __name__ == "__main__":
    print("Testando retriever...")
    result = retrieve_context("seguro de vida")
    print(f"Resultado: {len(result)} caracteres")
    if result:
        print(result[:300])