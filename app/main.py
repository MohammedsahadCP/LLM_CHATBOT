import os
from dotenv import load_dotenv


load_dotenv(dotenv_path=".env")
google_api_key=os.getenv("GOOGLE_API_KEY")
groq_api_key=os.getenv("GROQ_API_KEY")

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from fastapi import FastAPI
app=FastAPI()





llm=ChatGroq(model="openai/gpt-oss-120b")

from langchain_core.messages import HumanMessage,AIMessage
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

store={}

def get_session_history(session_id:str)->BaseChatMessageHistory:
    if session_id not in store:
        store[session_id]=ChatMessageHistory()
    return store[session_id]

with_message_history=RunnableWithMessageHistory(llm,get_session_history)




@app.get("/llm")
def ask_llm(que:str):
    response=with_message_history.invoke(
        {"messages":[HumanMessage(content=que)]},
        config={"configurable":{"session_id":"chat1"}}
    )
    # response=llm.invoke(que)
    history=store["chat1"].messages

    return {
        "response":response.content,
        "history":[
            {"role":"user" if m.type == "human" else "bot","text":m.content}
            for m in history
        ]
            
            }

from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app.mount("/static",StaticFiles(directory="static"),name="static")
@app.get("/llmui")
def llmui():
    return FileResponse("static/index.html")


from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],

)




if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=True,
    )