from fastapi import FastAPI
from pydantic import BaseModel
from rag import search, reset_session
from groq import Groq
from transformers import pipeline
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

groq = Groq(api_key=os.getenv("API_KEY"))

qa_model = pipeline(
    "question-answering",
    model="deepset/roberta-base-squad2"
)

# text_gen = pipeline(
#     "text-generation",
#     model="TinyLlama/TinyLlama-1.1B-Chat-v1.0"
# )


class ChatRequest(BaseModel):
    query: str
    file_name: str
    session_id: str


@app.post("/chat/groq")
def chat_groq(request: ChatRequest):

    contexts = search(
        request.file_name,
        request.query,
        request.session_id
    )

    context = "\n".join(contexts)

    response = groq.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "Answer only using context"
            },
            {
                "role": "user",
                "content": f"""
Context:
{context}

Question:
{request.query}

Answer:
"""
            }
        ],
        temperature=0.3
    )

    return {
        "answer": response.choices[0].message.content
    }


@app.post("/chat/qa")
def chat_qa(request: ChatRequest):

    contexts = search(
        request.file_name,
        request.query,
        request.session_id
    )

    context = " ".join(contexts)

    result = qa_model(
        question=request.query,
        context=context
    )

    return {
        "answer": result["answer"],
        "score": result["score"]
    }


# @app.post("/chat/text-generation")
# def chat_text_generation(request: ChatRequest):

#     contexts = search(
#         request.file_name,
#         request.query,
#         request.session_id
#     )

#     context = "\n".join(contexts)

#     prompt = f"""
# Context:
# {context}

# Question:
# {request.query}

# Answer:
# """

#     result = text_gen(
#         prompt,
#         max_new_tokens=150
#     )

#     return {
#         "answer": result[0]["generated_text"]
#     }


@app.post("/reset")
def reset(session_id: str):
    reset_session(session_id)
    return {"message": "session reset"}