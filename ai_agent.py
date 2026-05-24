import os
from langchain_openai import AzureOpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.text_splitter import CharacterTextSplitter
from langchain.chains import RetrievalQA
from langchain_openai import AzureChatOpenAI
from dotenv import load_dotenv


load_dotenv()

def build_knowledge_base(md_files, faiss_path="index"):
    embeddings = AzureOpenAIEmbeddings(
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        api_version="2024-02-15-preview",
        azure_deployment=os.getenv("AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT"),
    )
    if os.path.exists(faiss_path):
        db = FAISS.load_local(faiss_path, embeddings, allow_dangerous_deserialization=True)
    else:
        docs = [f"{f['path']}\n{f['content']}" for f in md_files]
        splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
        split_docs = splitter.create_documents(docs)
        db = FAISS.from_documents(split_docs, embeddings)
        db.save_local(faiss_path)
    return db

def get_qa_chain(db):
    llm = AzureChatOpenAI(
        azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        api_version="2024-02-15-preview",
        deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
    )
    return RetrievalQA.from_chain_type(llm=llm, retriever=db.as_retriever())
