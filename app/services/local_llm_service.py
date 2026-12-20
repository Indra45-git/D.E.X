"""
LOCAL LLM SERVICE MODULE
========================

This module provides local offline GGUF model execution using `llama-cpp-python`.
Models are auto-loaded from `models/llm/` or configured via `LOCAL_LLM_MODEL_PATH`.

It implements both non-streaming (`get_response`) and streaming (`stream_response`)
methods, drawing context from the local Vector Store.
"""

from typing import List, Optional, Iterator
from pathlib import Path
import logging
import time

from app.services.vector_store import VectorStoreService
from config import (
    LOCAL_LLM_DIR,
    LOCAL_LLM_MODEL_PATH,
    LOCAL_LLM_N_GPU_LAYERS,
    LOCAL_LLM_N_CTX,
    DEX_SYSTEM_PROMPT,
    GENERAL_CHAT_ADDENDUM
)

logger = logging.getLogger("D.E.X")

class LocalLlmService:
    def __init__(self, vector_store_service: VectorStoreService):
        self.vector_store_service = vector_store_service
        self.llm = None
        self.model_path = None
        self.is_loaded = False

        self._find_and_load_model()

    def _find_and_load_model(self):
        """Locate GGUF model file and pre-load into llama_cpp engine."""
        path_to_check = None

        if LOCAL_LLM_MODEL_PATH:
            p = Path(LOCAL_LLM_MODEL_PATH)
            if not p.is_absolute():
                p = LOCAL_LLM_DIR / p
            if p.exists() and p.suffix.lower() == ".gguf":
                path_to_check = p

        if not path_to_check:
            # Auto-detect first .gguf file in models/llm/
            gguf_files = sorted(list(LOCAL_LLM_DIR.glob("*.gguf")))
            if gguf_files:
                path_to_check = gguf_files[0]

        if not path_to_check or not path_to_check.exists():
            logger.info("[LOCAL-LLM] No GGUF model found in models/llm/. Local LLM mode disabled until a .gguf file is added.")
            return

        try:
            from llama_cpp import Llama

            logger.info(f"[LOCAL-LLM] Loading GGUF model pre-loaded from: {path_to_check.name} (n_gpu_layers={LOCAL_LLM_N_GPU_LAYERS}, n_ctx={LOCAL_LLM_N_CTX})...")
            start_t = time.time()

            self.llm = Llama(
                model_path=str(path_to_check),
                n_gpu_layers=LOCAL_LLM_N_GPU_LAYERS,
                n_ctx=LOCAL_LLM_N_CTX,
                verbose=False
            )

            elapsed = time.time() - start_t
            self.model_path = path_to_check
            self.is_loaded = True
            logger.info(f"[LOCAL-LLM] Pre-loaded local model successfully in {elapsed:.2f}s!")

        except ImportError:
            logger.warning("[LOCAL-LLM] `llama-cpp-python` package not installed. Install with: pip install llama-cpp-python")
        except Exception as e:
            logger.error(f"[LOCAL-LLM] Failed to load local GGUF model {path_to_check}: {e}")

    def is_available(self) -> bool:
        return self.is_loaded and self.llm is not None

    def _build_messages(self, question: str, chat_history: List[tuple]) -> list:
        # Retrieve vector store context safely
        context_str = ""
        try:
            if self.vector_store_service:
                docs = self.vector_store_service.similarity_search(question, k=3)
                if docs:
                    context_str = "\n".join([f"- {d.page_content}" for d in docs])
        except Exception as e:
            logger.warning(f"[LOCAL-LLM] Vector store context retrieval failed: {e}")

        system_content = f"{DEX_SYSTEM_PROMPT}\n{GENERAL_CHAT_ADDENDUM}"
        if context_str:
            system_content += f"\n\n=== RELEVANT CONTEXT ===\n{context_str}"


        messages = [{"role": "system", "content": system_content}]

        # Include chat history pairs
        for u_msg, a_msg in chat_history:
            if u_msg:
                messages.append({"role": "user", "content": u_msg})
            if a_msg:
                messages.append({"role": "assistant", "content": a_msg})

        messages.append({"role": "user", "content": question})
        return messages

    def get_response(self, question: str, chat_history: List[tuple], *args, **kwargs) -> str:
        if not self.is_available():
            raise RuntimeError("Local LLM model is not loaded. Ensure a .gguf file is placed in models/llm/.")

        messages = self._build_messages(question, chat_history)

        res = self.llm.create_chat_completion(
            messages=messages,
            temperature=0.7,
            max_tokens=1024
        )

        return res["choices"][0]["message"]["content"]

    def stream_response(self, question: str, chat_history: List[tuple], *args, **kwargs) -> Iterator[str]:
        if not self.is_available():
            yield "Local LLM model is not loaded. Please place a `.gguf` file inside `models/llm/` directory."
            return

        messages = self._build_messages(question, chat_history)

        response_stream = self.llm.create_chat_completion(
            messages=messages,
            stream=True,
            temperature=0.7,
            max_tokens=1024
        )

        for chunk in response_stream:
            delta = chunk["choices"][0]["delta"]
            if "content" in delta:
                yield delta["content"]
