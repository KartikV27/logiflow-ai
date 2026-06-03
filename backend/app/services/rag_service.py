
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma
from app.core.config import settings
import os

class RAGService:
    def __init__(self, persist_directory="./chroma_db"):
        self.embeddings = GoogleGenerativeAIEmbeddings(
            model="models/embedding-001",
            google_api_key=settings.GEMINI_API_KEY
        )
        self.persist_directory = persist_directory
        self.vector_store = None
        self._load_vector_store()

    def _load_vector_store(self):
        if os.path.exists(self.persist_directory):
            self.vector_store = Chroma(
                persist_directory=self.persist_directory,
                embedding_function=self.embeddings
            )
        else:
            self.vector_store = None

    def ingest_data(self, source_dir: str):
        if not os.path.exists(source_dir):
            raise ValueError(f"Directory {source_dir} does not exist")

        # Load documents
        loaders = {
            ".txt": TextLoader,
            ".pdf": PyPDFLoader
        }
        
        documents = []
        for root, _, files in os.walk(source_dir):
            for file in files:
                ext = os.path.splitext(file)[1]
                if ext in loaders:
                    loader_cls = loaders[ext]
                    file_path = os.path.join(root, file)
                    try:
                        loader = loader_cls(file_path)
                        documents.extend(loader.load())
                        print(f"Loaded {file}")
                    except Exception as e:
                        print(f"Failed to load {file}: {e}")

        if not documents:
            print("No documents found to ingest.")
            return

        # Split text
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        texts = text_splitter.split_documents(documents)

        # Create/Update Vector Store
        if self.vector_store:
            self.vector_store.add_documents(texts)
        else:
            self.vector_store = Chroma.from_documents(
                documents=texts,
                embedding=self.embeddings,
                persist_directory=self.persist_directory
            )
        
        # self.vector_store.persist() # Chroma 0.4+ persists automatically
        print(f"Ingested {len(texts)} chunks.")

    def query(self, query_text: str, k: int = 4) -> str:
        if not self.vector_store:
            return ""
        
        docs = self.vector_store.similarity_search(query_text, k=k)
        return "\n\n".join([doc.page_content for doc in docs])

rag_service = RAGService()
