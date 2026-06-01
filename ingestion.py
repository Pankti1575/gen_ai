from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter   #split
from langchain_openai import OpenAIEmbeddings    # for embed
from dotenv import load_dotenv
from pymongo import MongoClient
import os

load_dotenv()

loader = PyPDFLoader("Pankti Resume.pdf")

documents = loader.load()   # document variable in which our document is load by using .load

#split the data
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

docs = text_splitter.split_documents(documents)
#print(docs)

#embed data
embeddings = OpenAIEmbeddings(
    api_key=os.getenv("OPENAI_API_KEY")
)

client = MongoClient("mongodb+srv://admin:admin@cluster0.0knsojy.mongodb.net/?appName=Cluster0")

db = client["LDRP_RAG"]  # database name
collection = db["documents"]   #table name

for doc in docs:
    embedding = embeddings.embed_query(doc.page_content)
    document_data = {
        "text" : doc.page_content,
        "embedding" : embedding
    }
    collection.insert_one(document_data)

print("Document ingested and embeddings stored in MongoDB")