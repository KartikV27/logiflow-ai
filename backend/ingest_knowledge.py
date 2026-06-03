
import asyncio
import sys
import os

# Add backend to path
sys.path.append(os.getcwd())

from app.services.rag_service import rag_service

def main():
    knowledge_dir = "knowledge_base"
    print(f"Ingesting data from {knowledge_dir}...")
    rag_service.ingest_data(knowledge_dir)
    print("Ingestion complete.")

if __name__ == "__main__":
    main()
