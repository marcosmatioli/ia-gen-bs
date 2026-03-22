from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from pathlib import Path
import shutil

# Caminhos
current_dir = Path(__file__).parent
DOCS_PATH = current_dir.parent / "docs"
CHROMA_PATH = current_dir.parent / "chroma_db"

print(f"Pasta atual: {current_dir}")
print(f"Pasta de documentos: {DOCS_PATH}")
print(f"ChromaDB: {CHROMA_PATH}")

if not DOCS_PATH.exists():
    print("Pasta docs não encontrada!")
    exit(1)

# Limpar banco antigo
if CHROMA_PATH.exists():
    shutil.rmtree(CHROMA_PATH)

documents = []

# Ler TODOS os arquivos .txt da pasta
for file_path in DOCS_PATH.glob("*.txt"):
    print(f"Carregando: {file_path.name}")

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read().strip()

    if not content:
        print(f"Arquivo vazio ignorado: {file_path.name}")
        continue

    # Nome do produto vem do nome do arquivo
    produto = file_path.stem.replace("_", " ").title()

    documents.append(
        Document(
            page_content=content,
            metadata={
                "source": file_path.name,
                "produto": produto
            }
        )
    )

print(f"Total de documentos carregados: {len(documents)}")

# Embeddings
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# Criar Chroma
db = Chroma.from_documents(
    documents=documents,
    embedding=embeddings,
    persist_directory=str(CHROMA_PATH),
    collection_name="bradesco_docs"
)

print("✅ ChromaDB criado com sucesso!")