# ingest.py - SEM langchain_community
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path
import shutil

# Para carregar texto - alternativa SEM TextLoader do community
def load_text_file(file_path: str) -> str:
    """Carrega arquivo de texto sem usar TextLoader"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

# Caminhos
current_dir = Path(__file__).parent
DATA_PATH = current_dir.parent / "docs" / "bradesco_seguros_portfolio_rag.txt"
CHROMA_PATH = current_dir.parent / "chroma_db"

print(f"Documento: {DATA_PATH}")
print(f"ChromaDB: {CHROMA_PATH}")

# Verificar arquivo
if not DATA_PATH.exists():
    print(f"Arquivo não encontrado!")
    exit(1)

# 1. Carregar documento MANUALMENTE
print("Carregando documento...")
try:
    text_content = load_text_file(str(DATA_PATH))
    from langchain_core.documents import Document
    docs = [Document(page_content=text_content, metadata={"source": "bradesco_seguros_portfolio_rag.txt"})]
    print(f"Carregado: {len(text_content)} caracteres")
except Exception as e:
    print(f"Erro ao carregar: {e}")
    exit(1)

# 2. Dividir texto
print("Dividindo documento...")
splitter = RecursiveCharacterTextSplitter(
    chunk_size=600,
    chunk_overlap=100,
    separators=["\n\n", "\n", " "]
)
chunks = splitter.split_documents(docs)
print(f"Dividido em {len(chunks)} chunks")

# 3. Embeddings
print("Criando embeddings...")
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# 4. Criar ChromaDB
print("Criando ChromaDB...")
if CHROMA_PATH.exists():
    shutil.rmtree(CHROMA_PATH)

db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory=str(CHROMA_PATH),
    collection_name="bradesco_docs"
)

print(f"ChromaDB criado com {len(chunks)} documentos")
print("Ingestão concluída!")