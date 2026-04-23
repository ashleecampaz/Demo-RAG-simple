import os
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# 📁 Rutas
BASE_DIR = Path(__file__).resolve().parent
DOCUMENTS_PATH = BASE_DIR / "documents"
CHROMA_PATH = BASE_DIR / "vectorstore" / "chroma_db"


def load_documents():
    """
    Carga documentos PDF y Markdown desde la carpeta documents/
    """
    documents = []

    for file in os.listdir(DOCUMENTS_PATH):
        file_path = DOCUMENTS_PATH / file

        if file.endswith(".pdf"):
            loader = PyPDFLoader(str(file_path))

        elif file.endswith(".md") or file.endswith(".txt"):
            loader = TextLoader(str(file_path), encoding="utf-8")

        else:
            continue

        docs = loader.load()
        documents.extend(docs)

    return documents


def split_documents(documents):
    """
    Divide documentos en chunks para mejorar recuperación semántica
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )

    return splitter.split_documents(documents)


def add_metadata(chunks):
    """
    Añade metadata obligatoria para filtrado por autor
    """
    for chunk in chunks:
        chunk.metadata["author"] = "Louis Rosenfeld"

    return chunks


def main():
    print("📥 Cargando documentos...")
    documents = load_documents()

    if not documents:
        print("⚠️ No se encontraron documentos en /documents")
        return

    print(f"📄 Documentos cargados: {len(documents)}")

    print("✂️ Dividiendo en chunks...")
    chunks = split_documents(documents)
    print(f"🧩 Total chunks: {len(chunks)}")

    print("🏷️ Añadiendo metadata...")
    chunks = add_metadata(chunks)

    print("🧠 Inicializando embeddings locales...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("💾 Creando vectorstore (Chroma)...")

    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(CHROMA_PATH)
    )

    vectordb.persist()

    print("✅ Indexación completada con embeddings locales.")


if __name__ == "__main__":
    main()