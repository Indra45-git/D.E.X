""" 
VECTOR STORE SERVICE MODULE
===========================
This service builds and queries the FAISS vector index used for context retrieval.
Learning data (database/learning_data/ *. txt) and past chats (database/chats_data/ *. json)
are loaded at startup, split into chunks, embedded with HuggingFace, and stored in FAISS.
When the user asks a question we embed it and retrieve the k most similar chunks; only
those chunks are sent to the LLM, so token usage is bounded.

LIFECYCLE:
    - create_vector_store(): Load all .txt and .json, chunk, embed, build FAISS, save to disk.
      Called once at startup. Restart the server after adding new .txt files so they are included.
    - get_retriever(k): Return a retriever that fetches k nearest chunks for a query string.
    - save_vector_store(): Write the current FAISS index to database/vector_store/ (called after create).

Embeddings run locally (sentence-transformers); no extra API key. Groq and Realtime services
call get retriever() for every request to get context.
"""

import hashlib
import json
import logging
from pathlib import Path
from typing import List, Optional, Any
from langchain_core.documents import Document
from config import (
    LEARNING_DATA_DIR,
    CHATS_DATA_DIR,
    VECTOR_STORE_DIR,
    EMBEDDING_MODEL,
    EMBEDDING_MODEL_PATH,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
)

logger = logging.getLogger("D.E.X")
logging.getLogger("faiss.loader").setLevel(logging.WARNING)


class _EmptyRetriever:
    """Fallback retriever returned when vector embeddings are unavailable (e.g. lightweight cloud deploy)."""

    def invoke(self, _query: str) -> List[Document]:
        return []



# =========================================================================
# VECTOR STORE SERVICE CLASS
# =========================================================================

class VectorStoreService:
    """ 
    Builds a FAISS index from learning_data .txt files and chats_data .json files,
    and provides a retriever to fetch the k most relevant chunks for a query.
    """
    def __init__(self):
        """Create the embedding model (ultra-fast ONNX or fallback) and text splitter."""
        self.embeddings = None
        self.text_splitter = None
        self.vector_store: Optional[Any] = None
        self._retriever_cache: dict = {}

        onnx_file = EMBEDDING_MODEL_PATH / "model.onnx"
        if onnx_file.exists():
            try:
                from app.services.onnx_embed_service import OnnxEmbeddings
                self.embeddings = OnnxEmbeddings(EMBEDDING_MODEL_PATH)
            except Exception as e:
                logger.warning("[VECTOR] ONNX embeddings unavailable (%s); vector store disabled.", e)
        else:
            try:
                from langchain_huggingface import HuggingFaceEmbeddings
                if EMBEDDING_MODEL_PATH.exists() and any(EMBEDDING_MODEL_PATH.iterdir()):
                    try:
                        target_model = EMBEDDING_MODEL_PATH.relative_to(Path.cwd()).as_posix()
                    except ValueError:
                        target_model = "models/embed-model"
                    model_kwargs = {"device": "cpu", "local_files_only": True}
                else:
                    target_model = EMBEDDING_MODEL
                    model_kwargs = {"device": "cpu"}

                self.embeddings = HuggingFaceEmbeddings(
                    model_name=target_model,
                    model_kwargs=model_kwargs,
                    encode_kwargs={"normalize_embeddings": True},
                )
            except ImportError:
                logger.warning("[VECTOR] Local embedding packages not installed; running without vector memory.")
            except Exception as e:
                logger.warning("[VECTOR] Could not initialize HuggingFace embeddings (%s); vector store disabled.", e)

        if self.embeddings is not None:
            try:
                from langchain_text_splitters import RecursiveCharacterTextSplitter
                self.text_splitter = RecursiveCharacterTextSplitter(
                    chunk_size=CHUNK_SIZE,
                    chunk_overlap=CHUNK_OVERLAP,
                )
            except ImportError:
                logger.warning("[VECTOR] langchain-text-splitters not installed; vector store disabled.")
                self.embeddings = None
   
    
# =========================================================================
# LOAD DOCUMENTS FROM DISK
# =========================================================================

    def load_learning_data(self) -> List[Document]:
        """Read all .txt files in database/learning_data/ and return one Document per file (content + source name). """
        documents = []
        for file_path in sorted(LEARNING_DATA_DIR.glob("*.txt")):
            try:

                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read().strip()
                    if content:
                        documents.append(Document(page_content=content, metadata={"source": str(file_path.name)}))
                        logger.info("[VECTOR] Loaded learning data: %s (%d chars)", file_path.name, len(content))
            except Exception as e:
                logger.warning("Could not load learning data file %s: %s", file_path, e)
        logger.info("[VECTOR] Total learning data files loaded: %d", len(documents))
        return documents


    def load_chat_history(self) -> List[Document]:
        """Load all .json files in database/chats_data/; turn each into one Document (User:/Assistant: lines)."""
        documents = []
        for file_path in sorted(CHATS_DATA_DIR.glob("*.json")):
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    chat_data = json.load(f)

                messages = chat_data.get("messages", [])
                if not isinstance(messages, list):
                    continue

                lines = []
                for msg in messages:
                    if not isinstance(msg, dict):
                        continue

                    role = msg.get("role") or "assistant"
                    content = msg.get("content") or ""
                    prefix = "User: " if role == "user" else "Assistant: "
                    lines.append(prefix + content)
                chat_content = "\n".join(lines)
            
                if chat_content.strip():
                    documents.append(Document(page_content=chat_content, metadata={"source": f"chat_{file_path.stem}"}))
                    logger.info("[VECTOR] Loaded chat history: %s (%d messages)", file_path.name, len(messages))
            except Exception as e:
                logger.warning("Could not load chat history file %s: %s", file_path, e)
        logger.info("[VECTOR] Total chat history files loaded: %d", len(documents))
        return documents

    def _compute_data_signature(self) -> str:
        """Compute a quick hash/timestamp signature of all files in learning_data and chats_data."""
        h = hashlib.md5()
        for p in sorted(LEARNING_DATA_DIR.glob("*.txt")):
            stat = p.stat()
            h.update(f"{p.name}:{stat.st_mtime}:{stat.st_size}".encode("utf-8"))
        for p in sorted(CHATS_DATA_DIR.glob("*.json")):
            stat = p.stat()
            h.update(f"{p.name}:{stat.st_mtime}:{stat.st_size}".encode("utf-8"))
        return h.hexdigest()

# =========================================================================
# BUILD AND SAVE FAISS INDEX
# =========================================================================

    def create_vector_store(self) -> Optional[Any]:
        """
        Load vector store from disk cache if files are unchanged.
        Otherwise loads learning data + chats_data, chunks, embeds, builds FAISS, and saves.
        """
        if self.embeddings is None or self.text_splitter is None:
            logger.info("[VECTOR] Vector store disabled (no embedding engine available).")
            return None

        try:
            from langchain_community.vectorstores import FAISS
        except ImportError:
            logger.warning("[VECTOR] langchain-community/FAISS not installed; vector store disabled.")
            return None

        sig_file = VECTOR_STORE_DIR / "cache_sig.txt"
        index_file = VECTOR_STORE_DIR / "index.faiss"
        current_sig = self._compute_data_signature()

        if index_file.exists() and sig_file.exists():
            try:
                cached_sig = sig_file.read_text(encoding="utf-8").strip()
                if cached_sig == current_sig:
                    self.vector_store = FAISS.load_local(
                        str(VECTOR_STORE_DIR),
                        self.embeddings,
                        allow_dangerous_deserialization=True,
                    )
                    count = self.vector_store.index.ntotal if hasattr(self.vector_store, "index") else 0
                    logger.info("[VECTOR] FAISS index loaded from cache with %d vectors", count)
                    self._retriever_cache.clear()
                    return self.vector_store
            except Exception as e:
                logger.warning("[VECTOR] Could not load disk cache (%s), rebuilding...", e)

        learning_docs = self.load_learning_data()
        chat_docs = self.load_chat_history()
        all_documents = learning_docs + chat_docs
        logger.info("[VECTOR] Total documents to index: %d (learning: %d, chat: %d)",
                    len(all_documents), len(learning_docs), len(chat_docs))

        if not all_documents:
            self.vector_store = FAISS.from_texts(["No data available yet."], self.embeddings)
            logger.info("[VECTOR] No documents found, created placeholder index")

        else:
            chunks = self.text_splitter.split_documents(all_documents)
            logger.info("[VECTOR] Split into %d chunks (chunk_size=%d, overlap=%d)",
                        len(chunks), CHUNK_SIZE, CHUNK_OVERLAP)

            self.vector_store = FAISS.from_documents(chunks, self.embeddings)
            logger.info("[VECTOR] FAISS index built successfully with %d vectors", len(chunks))

        self._retriever_cache.clear()
        self.save_vector_store()
        try:
            sig_file.write_text(current_sig, encoding="utf-8")
        except Exception:
            pass
        return self.vector_store
    
    def save_vector_store(self):
        """Write the current FAISS index to database/vector_store/. On error we only log"""
        if self.vector_store:
            try:
                self.vector_store.save_local(str(VECTOR_STORE_DIR))
            except Exception as e:
                logger.error("Failed to save vector store to disk: %s", e)
                
# =========================================================================
# RETRIEVER FOR CONTEXT
# =========================================================================
    
    def get_retriever(self, k: int = 10):
        if not self.vector_store:
            return _EmptyRetriever()
        if k not in self._retriever_cache:
            self._retriever_cache[k] = self.vector_store.as_retriever(search_kwargs={"k": k})
        return self._retriever_cache[k]

    def similarity_search(self, query: str, k: int = 3) -> List[Document]:
        """Perform similarity search on the FAISS index."""
        if not self.vector_store:
            logger.warning("[VECTOR] similarity_search called before vector_store initialized.")
            return []
        return self.vector_store.similarity_search(query, k=k)

        