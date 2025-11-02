from src.data_loader import load_all_documents
from src.vectorstore import FaissVectorStore
from src.search import RAGSearch

# Example usage
if __name__ == "__main__":
    
    store = FaissVectorStore("faiss_store")

    # build if not exists
    # docs = load_all_documents("data")
    # store.build_from_documents(docs)

    # load if exists
    store.load()

    # Example query
    rag_search = RAGSearch()
    query = "What is machine learning?"
    summary = rag_search.search_and_summarize(query, top_k=3)
    print("Summary:", summary)