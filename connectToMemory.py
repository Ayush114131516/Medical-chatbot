from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import RetrievalQA
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

db_path = "db/"

CUSTOM_PROMPT_TEMPLATE = """
Use the pieces of information provided in the context to answer user's question.
If you don't know the answer, just say that you don't know, don't try to make up an answer.
Don't provide anything out of the given context.

Context: {context}
Question: {question}

Start the answer directly. No small talk please.
"""

def loadLLM():
    llm = OllamaLLM(model="phi4-mini",
                    temperature=0.5, 
                    # num_gpu=0
    )
    return llm

def loadPrompt():
    prompt = PromptTemplate(
        template=CUSTOM_PROMPT_TEMPLATE,
        input_variables=["context", "question"]
    )
    return prompt

def loadDB():
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    db = Chroma(persist_directory=db_path, embedding_function=embedding_model)
    return db

def buildChain():
    qa_chain = RetrievalQA.from_chain_type(
        llm=loadLLM(),
        chain_type="stuff",
        retriever=loadDB().as_retriever(search_kwargs={"k": 5}),
        return_source_documents=True,
        chain_type_kwargs={"prompt": loadPrompt()}
    )
    return qa_chain

if __name__ == "__main__":
    chain = buildChain()
    user_query = input("Write Query Here: ")
    response = chain.invoke({"query": user_query})
    print("\nRESULT:\n", response["result"])
    for i, doc in enumerate(response["source_documents"]):
        print(f"\n[{i+1}] {doc.metadata.get('source', 'unknown')}")
        print(doc.page_content[:200], "...")