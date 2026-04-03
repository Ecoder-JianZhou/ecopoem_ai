from app.rag.ingest import build_or_load_index

def ask_documents(question: str) -> str:
    index = build_or_load_index()
    query_engine = index.as_query_engine(similarity_top_k=5)
    response = query_engine.query(question)
    return str(response)