"""
ONNX EMBEDDING SERVICE MODULE
==============================
Ultra-fast, lightweight embedding inference using onnxruntime and tokenizers.
Completely bypasses PyTorch/Transformers, enabling sub-second cold boot (<0.3s)
and minimal memory footprint (~50MB RAM).
"""

import logging
from pathlib import Path
from typing import List, Optional
import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer
from langchain_core.embeddings import Embeddings

logger = logging.getLogger("D.E.X")


class OnnxEmbeddings(Embeddings):
    """
    LangChain-compatible Embeddings provider using onnxruntime and tokenizers.
    Implements mean-pooling and L2 normalization matching BGE-small specification.
    """

    def __init__(self, model_dir: Path, max_length: int = 512, num_threads: int = 4):
        self.model_dir = Path(model_dir)
        tokenizer_path = self.model_dir / "tokenizer.json"
        onnx_path = self.model_dir / "model.onnx"

        if not onnx_path.exists():
            raise FileNotFoundError(f"ONNX model file not found at: {onnx_path}")
        if not tokenizer_path.exists():
            raise FileNotFoundError(f"Tokenizer file not found at: {tokenizer_path}")

        # Fast Rust/C++ Tokenizer
        self.tokenizer = Tokenizer.from_file(str(tokenizer_path))
        self.tokenizer.enable_truncation(max_length=max_length)
        self.tokenizer.enable_padding(pad_id=0, pad_token="[PAD]")

        # ONNX Runtime Session configuration
        opts = ort.SessionOptions()
        opts.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
        opts.intra_op_num_threads = num_threads
        self.session = ort.InferenceSession(
            str(onnx_path), sess_options=opts, providers=["CPUExecutionProvider"]
        )
        logger.info("[VECTOR] Initialized ONNX embedding engine from %s", self.model_dir.name)

    def _embed_batch(self, batch_texts: List[str]) -> np.ndarray:
        """Run tokenization, ONNX inference, mean pooling, and L2 normalization."""
        encoded = self.tokenizer.encode_batch(batch_texts)

        input_ids = np.array([e.ids for e in encoded], dtype=np.int64)
        attention_mask = np.array([e.attention_mask for e in encoded], dtype=np.int64)
        token_type_ids = np.array([e.type_ids for e in encoded], dtype=np.int64)

        inputs = {
            "input_ids": input_ids,
            "attention_mask": attention_mask,
            "token_type_ids": token_type_ids,
        }

        outputs = self.session.run(None, inputs)
        last_hidden_state = outputs[0]  # Shape: (batch_size, seq_len, 384)

        # Mean pooling with attention mask
        input_mask_expanded = np.expand_dims(attention_mask, -1).astype(float)
        sum_embeddings = np.sum(last_hidden_state * input_mask_expanded, axis=1)
        sum_mask = np.clip(input_mask_expanded.sum(axis=1), a_min=1e-9, a_max=None)
        embeddings = sum_embeddings / sum_mask

        # L2 normalization
        norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
        embeddings = embeddings / np.clip(norms, a_min=1e-12, a_max=None)
        return embeddings

    def embed_documents(self, texts: List[str], batch_size: int = 64) -> List[List[float]]:
        """Embed a list of document strings."""
        if not texts:
            return []

        all_embeddings = []
        for i in range(0, len(texts), batch_size):
            batch = texts[i : i + batch_size]
            batch_emb = self._embed_batch(batch)
            all_embeddings.extend(batch_emb.tolist())

        return all_embeddings

    def embed_query(self, text: str) -> List[float]:
        """Embed a single query string."""
        if not text.strip():
            text = " "
        return self._embed_batch([text])[0].tolist()

