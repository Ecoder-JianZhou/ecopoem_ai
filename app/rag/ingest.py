from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, StorageContext, load_index_from_storage
from app.core.paths import PAPERS_DIR, STORAGE_DIR

def build_or_load_index():
    if any(STORAGE_DIR.iterdir()):
        storage_context = StorageContext.from_defaults(persist_dir=str(STORAGE_DIR))
        return load_index_from_storage(storage_context)

    documents = SimpleDirectoryReader(str(PAPERS_DIR)).load_data()
    index = VectorStoreIndex.from_documents(documents)
    index.storage_context.persist(persist_dir=str(STORAGE_DIR))
    return index