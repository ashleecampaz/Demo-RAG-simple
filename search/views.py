from django.shortcuts import render

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

from langchain_community.chat_models import ChatOllama

from langchain_core.prompts import ChatPromptTemplate
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains.retrieval import create_retrieval_chain


CHROMA_PATH = "vectorstore/chroma_db"


def get_chain():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectordb = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embeddings
    )

    retriever = vectordb.as_retriever(
        search_kwargs={
            "k": 4,
            "filter": {"author": "Louis Rosenfeld"}
        }
    )

    # 🔥 LLM LOCAL (sin cuota)
    llm = ChatOllama(
        model="llama3",
        base_url="http://host.docker.internal:11434"
    )

    prompt = ChatPromptTemplate.from_template("""
Responde basandote PRINCIPALMENTE en el contexto proporcionado, en caso de no encontrar toda la informacion necesaria, responde con lo que sepas pero indicando que no tienes toda la información. Genera la respuesta en ESPAÑOL.

Contexto:
{context}

Pregunta:
{input}
""")

    document_chain = create_stuff_documents_chain(llm, prompt)

    retrieval_chain = create_retrieval_chain(
        retriever,
        document_chain
    )

    return retrieval_chain


def index(request):
    context = {}

    if request.method == "POST":
        query = request.POST.get("query")

        try:
            chain = get_chain()

            result = chain.invoke({
                "input": query
            })

            context = {
                "query": query,
                "response": result["answer"]
            }

        except Exception as e:
            context = {
                "query": query,
                "response": f"Error procesando la consulta: {str(e)}"
            }

    return render(request, "index.html", context)