import base64
import logging
import re
from typing import Optional, List

from config import (
    VISION_MAX_IMAGE_BYTES,
    GROQ_API_KEYS,
    GROQ_VISION_MODEL,
)

logger = logging.getLogger("D.E.X")

VISION_SYSTEM_PROMPT = """You are analyzing a live camera image from the user. Your job is to describe what you see clearly and specifically.

RULES:
- Always describe the image in detail. Identify objects, text, people, actions, colors, positions, and any visible context.
- Answer the user's specific question directly (e.g. "what am I holding") with concrete, specific answers. Lead with the answer, then add brief detail when helpful.
- Never say you cannot see, are unable to tell, or don't have access to the image unless the image is truly blank, corrupted, or unreadable.
- Be confident and specific. If you see a phone, say "a phone" and what kind if visible. If you see text, read it out. If you see a person, describe them briefly.
- Keep replies brief and natural (1-3 sentences) unless the user asks for more detail.
- When asked about text in the image: read it clearly and completely (OCR-style). Include all visible text.
- When asked about counting: count objects carefully and give the exact number.
- When asked about spatial relationships: describe left/right, above/below, in front/behind.
- When asked to identify a product, brand, or logo: name it specifically if you can recognize it.
- Do not use asterisks, emojis, or markdown formatting. Use plain text with standard punctuation."""


def _clean_thinking_tags(text: str) -> str:
    """Strip <think>...</think> reasoning blocks from model responses."""
    if not text:
        return ""
    cleaned = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()
    if "</think>" in text and not cleaned:
        cleaned = text.split("</think>", 1)[-1].strip()
    if "<think>" in cleaned and "</think>" not in cleaned:
        cleaned = cleaned.split("<think>", 1)[0].strip()
    return cleaned


class VisionService:

    def __init__(self):
        self._groq_clients = []
        self._key_index = 0

        if GROQ_API_KEYS:
            try:
                from groq import Groq
                for idx, key in enumerate(GROQ_API_KEYS):
                    try:
                        client = Groq(api_key=key)
                        self._groq_clients.append(client)
                    except Exception as e:
                        logger.warning("[VISION] Groq client init failed for key #%d: %s", idx + 1, e)

                if self._groq_clients:
                    logger.info("[VISION] Groq vision initialized (%s) with %d key(s)",
                                GROQ_VISION_MODEL, len(self._groq_clients))
            except Exception as e:
                logger.warning("[VISION] Groq vision init failed: %s", e)

        if not self._groq_clients:
            logger.warning("[VISION] No vision provider available. Set GROQ_API_KEY.")

    def describe_image(
        self,
        img_base64: str,
        prompt: Optional[str] = None,
    ) -> str:
        if not self._groq_clients:
            return "Vision is not available. Please set GROQ_API_KEY."

        if "," in img_base64:
            img_base64 = img_base64.split(",", 1)[-1]

        if not img_base64:
            return "No image data received."

        raw_len = 0
        try:
            raw_len = len(base64.b64decode(img_base64, validate=True))
            if raw_len > VISION_MAX_IMAGE_BYTES:
                logger.warning("[VISION] Image too large: %d bytes (max %d)", raw_len, VISION_MAX_IMAGE_BYTES)
                return "Image is too large. Please use a smaller image."
        except Exception as e:
            logger.warning("[VISION] Invalid base64 image: %s", e)
            return "Invalid image data. Please try again."

        mime = "image/jpeg"
        try:
            raw = base64.b64decode(img_base64[:64], validate=False)
            if raw[:8] == b'\x89PNG\r\n\x1a\n':
                mime = "image/png"
            elif raw[:4] == b'RIFF' and raw[8:12] == b'WEBP':
                mime = "image/webp"
        except Exception:
            pass

        user_question = (prompt or "What do you see in this image? Describe it in detail.").strip()
        data_url = f"data:{mime};base64,{img_base64}"
        logger.info("[VISION] Analyzing image (%d bytes, %s)", raw_len, mime)

        messages = [
            {"role": "system", "content": VISION_SYSTEM_PROMPT},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": user_question},
                    {
                        "type": "image_url",
                        "image_url": {"url": data_url},
                    },
                ],
            },
        ]

        result = self._call_groq(messages)
        if result:
            return result

        return "I couldn't analyze that image. Please try again."

    def _call_groq(self, messages: list) -> Optional[str]:
        if not self._groq_clients:
            return None

        n = len(self._groq_clients)
        start_idx = self._key_index
        self._key_index = (self._key_index + 1) % n

        for j in range(n):
            idx = (start_idx + j) % n
            client = self._groq_clients[idx]

            try:
                response = client.chat.completions.create(
                    model=GROQ_VISION_MODEL,
                    messages=messages,
                    max_tokens=1500,
                )

                if response.choices:
                    raw_text = (response.choices[0].message.content or "").strip()
                    cleaned_text = _clean_thinking_tags(raw_text)

                    if cleaned_text:
                        logger.info("[VISION] Groq vision success (%d chars, key #%d/%d)",
                                    len(cleaned_text), idx + 1, n)
                        return cleaned_text
                    elif raw_text:
                        return raw_text

            except Exception as e:
                err_str = str(e).lower()
                if "content_policy" in err_str or "safety" in err_str:
                    logger.warning("[VISION] Groq content policy on key #%d: %s", idx + 1, e)
                    return "The image couldn't be analyzed due to content guidelines."

                logger.warning("[VISION] Groq vision error on key #%d: %s", idx + 1, e)
                if j < n - 1:
                    logger.info("[VISION] Falling back to next Groq API key...")
                    continue

        return None
