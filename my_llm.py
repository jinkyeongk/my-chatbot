import argparse
from langchain_ollama.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.callbacks import CallbackManager,StreamingStdOutCallbackHandler


def request_llm(message):
    llm = ChatOllama(
        model ="joonoh/HyperCLOVAX-SEED-Text-Instruct-1.5B",
        #model ="gemma:7b",
        callbacks=CallbackManager([StreamingStdOutCallbackHandler()])
        )
    
    prompt = ChatPromptTemplate.from_template(
        """
        당신은 질문자의 친절한 비서야.
        {message}에 대해 간결하게 답변해줘.
        """
    )
    chain = prompt | llm
    return chain.invoke({"message":message})

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-m", default="안녕")
    args = parser.parse_args()
    request_llm(args.m)