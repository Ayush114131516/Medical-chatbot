from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

data_path = "data/"
db_path = "db/"

def loadPdf(data_path):
    loader = DirectoryLoader(data_path, glob="**/*.pdf", loader_cls=PyPDFLoader)
    documents = loader.load()
    return documents

documents = loadPdf(data_path)
print(f"Loaded {len(documents)} documents.")

def makeChunks(documents, chunk_size=1000, chunk_overlap=200):
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    split_docs = text_splitter.split_documents(documents)
    return split_docs

chunks = makeChunks(documents)
print(f"Created {len(chunks)} chunks.")

def createEmbeddings():
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    return embeddings

def storeInChroma(chunks, embeddings, db_path):
    db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=db_path
    )
    print(f"Stored {db._collection.count()} vectors in ChromaDB at '{db_path}'")
    return db

embeddings = createEmbeddings()
db = storeInChroma(chunks, embeddings, db_path)

# def loadChroma(db_path, embeddings):  
#     db = Chroma(
#         persist_directory=db_path,
#         embedding_function=embeddings
#     )
#     return db