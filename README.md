
# Demo RAG Simple

Este repositorio implementa un sistema **RAG (Retrieval-Augmented Generation)** utilizando **LangChain**, que permite enriquecer las respuestas de un modelo de lenguaje mediante el uso de documentos externos como fuente de conocimiento.

Los documentos de contexto deben ubicarse en la carpeta `documents/`, desde donde serán indexados y consultados dinámicamente.

#  Arquitectura

El proyecto está construido bajo el patrón **MTV (Model-Template-View)** utilizando el framework **Django**.

### Componentes principales

* **Modelo (Model)**: Gestión de datos e integración con el sistema de embeddings/documentos.
* **Vista (View)**: Lógica de negocio, procesamiento de consultas y comunicación con LangChain.
* **Template (Template)**: Interfaz de usuario para realizar consultas al sistema RAG.

---

# Requisitos

Antes de ejecutar el proyecto, asegúrate de contar con lo siguiente:

* **Ollama** instalado.
* Modelo **Llama 3** descargado en Ollama.
* **Docker** instalado y en ejecución.
* Crea un archivo  `.env` y agrega la variable `SECRET_KEY` y asignale un valor, esto es necesario para que Django ejecute.

# Ejecución del proyecto

## 1. Preparar documentos

Agrega los archivos que servirán como base de conocimiento en la carpeta:

```
documents/
```

---

## 2. Construir la imagen Docker

```bash
docker build -t rag_rosenfeld .
```

---

## 3. Ejecutar el contenedor

```bash
docker run -p 8000:8000 --env-file .env --name rag_container rag_rosenfeld
```

---

## 4. Realizar consultas

Una vez el servidor esté en ejecución, accede desde tu navegador a:

```
http://localhost:8000
```

Desde allí podrás interactuar con el sistema RAG y realizar consultas basadas en los documentos proporcionados.

---

# Ejemplo de uso
![interfaz de consulta](image.png)
![interfaz de consulta](image-1.png)

