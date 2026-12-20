import logging
import os
import sys
import subprocess
import ctypes
import time
from dataclasses import dataclass, field
from typing import List, Optional, Tuple, Dict, Any
from urllib.parse import quote, urlparse
from concurrent.futures import ThreadPoolExecutor, as_completed, TimeoutError as FuturesTimeoutError

from config import TASK_EXECUTION_TIMEOUT, CAMERA_CAPTURES_DIR
from app.services.decision_types import (
    INTENT_OPEN,
    INTENT_LAUNCH_APP,
    INTENT_SYSTEM_CONTROL,
    INTENT_MEDIA_CONTROL,
    INTENT_PLAY,
    INTENT_CAMERA,
    INTENT_OPEN_WEBCAM,
    INTENT_CLOSE_WEBCAM,
    INTENT_GENERATE_IMAGE,
    INTENT_CONTENT,
    INTENT_GOOGLE_SEARCH,
    INTENT_YOUTUBE_SEARCH,
    INTENT_CHAT,
)

logger = logging.getLogger("D.E.X")

@dataclass
class TaskResponse:
    text: str = ""
    wopens: List[str] = field(default_factory=list)
    plays: List[str] = field(default_factory=list)
    images: List[str] = field(default_factory=list)
    contents: List[str] = field(default_factory=list)
    googlesearches: List[str] = field(default_factory=list)
    youtubesearches: List[str] = field(default_factory=list)
    apps: List[dict] = field(default_factory=list)
    system_actions: List[dict] = field(default_factory=list)
    cam: Optional[dict] = None

    def to_actions_dict(self) -> dict:
        """Convert task response actions into a rich dictionary payload for APIs/UI."""
        return {
            "wopens": self.wopens,
            "plays": self.plays,
            "images": self.images,
            "contents": self.contents,
            "googlesearches": self.googlesearches,
            "youtubesearches": self.youtubesearches,
            "apps": self.apps,
            "system_actions": self.system_actions,
            "cam": self.cam,
        }

class TaskExecutor:

    def __init__(self, groq_service=None, local_llm_service=None):
        self.groq_service = groq_service
        self.local_llm_service = local_llm_service
        logger.info("[TASK] TaskExecutor initialized (Pollinations.ai for images, Local LLM fallback enabled)")

    # Public API wrappers for external services (e.g. TaskManager)
    def generate_image(self, payload: dict) -> Optional[tuple]:
        return self._do_generate_image(payload)

    def generate_content(self, payload: dict, chat_history: Optional[List[tuple]] = None) -> Optional[str]:
        return self._do_content(payload, chat_history)

    def launch_app(self, payload: dict) -> Optional[dict]:
        return self._do_launch_app(payload)

    def execute_system_control(self, payload: dict) -> Optional[dict]:
        return self._do_system_control(payload)

    def execute_media_control(self, payload: dict) -> Optional[dict]:
        return self._do_media_control(payload)

    def execute(
        self,
        intents: List[tuple],
        chat_history: Optional[List[tuple]] = None,
    ) -> TaskResponse:

        response = TaskResponse()
        tasks = []

        for intent_type, payload in intents:
            if intent_type == INTENT_OPEN:
                tasks.append(("wopen", self._do_open, payload))

            elif intent_type == INTENT_LAUNCH_APP:
                tasks.append(("app", self._do_launch_app, payload))

            elif intent_type == INTENT_SYSTEM_CONTROL:
                tasks.append(("system", self._do_system_control, payload))

            elif intent_type == INTENT_MEDIA_CONTROL:
                tasks.append(("system", self._do_media_control, payload))

            elif intent_type == INTENT_PLAY:
                tasks.append(("play", self._do_play, payload))

            elif intent_type == INTENT_GENERATE_IMAGE:
                tasks.append(("image", self._do_generate_image, payload))

            elif intent_type == INTENT_CONTENT:
                tasks.append(("content", lambda p: self._do_content(p, chat_history), payload))

            elif intent_type == INTENT_GOOGLE_SEARCH:
                tasks.append(("google", self._do_google_search, payload))

            elif intent_type == INTENT_YOUTUBE_SEARCH:
                tasks.append(("youtube", self._do_youtube_search, payload))

            elif intent_type == INTENT_OPEN_WEBCAM:
                response.cam = {"action": "open"}
                response.text = "Opening the webcam for you."

            elif intent_type == INTENT_CLOSE_WEBCAM:
                response.cam = {"action": "close"}
                response.text = "Webcam closed."

            elif intent_type == INTENT_CAMERA:
                response.cam = {"action": "open"}
                response.text = "Opening your webcam. Once it's on, send your message again and I'll describe what I see."

            elif intent_type == INTENT_CHAT:
                pass

        if not tasks:
            if not response.text and not response.cam:
                response.text = "I'm not sure what you'd like me to do. Could you clarify?"
            return response

        t0 = time.perf_counter()
        failed_tags: List[str] = []

        try:
            with ThreadPoolExecutor(max_workers=min(6, len(tasks))) as executor:
                futures = {
                    executor.submit(fn, p): (tag, fn, p)
                    for tag, fn, p in tasks
                }

                for future in as_completed(futures, timeout=TASK_EXECUTION_TIMEOUT):
                    tag, fn, payload = futures[future]
                    try:
                        result = future.result()
                        if tag == "wopen" and result:
                            if isinstance(result, str):
                                response.wopens.append(result)
                            elif isinstance(result, dict) and "url" in result:
                                response.wopens.append(result["url"])
                                if "app" in result:
                                    response.apps.append(result)

                        elif tag == "app" and result:
                            if isinstance(result, dict):
                                response.apps.append(result)

                        elif tag == "system" and result:
                            if isinstance(result, dict):
                                response.system_actions.append(result)

                        elif tag == "play" and result:
                            response.plays.append(result)

                        elif tag == "image" and result:
                            response.images.append(result)

                        elif tag == "content" and result:
                            response.contents.append(result)

                        elif tag == "google" and result:
                            response.googlesearches.append(result)

                        elif tag == "youtube" and result:
                            response.youtubesearches.append(result)

                    except Exception as e:
                        failed_tags.append(tag)
                        err_msg = str(e)[:100]
                        logger.warning("[TASK] Task %s failed: %s", tag, e)

                        if "content_policy" in err_msg.lower() or "safety" in err_msg.lower():
                            if tag == "image":
                                response.text = "I couldn't generate that image - it may violate content guidelines."

                        elif not response.text:
                            response.text = f"Something went wrong with that task: {err_msg}"

        except FuturesTimeoutError:
            logger.warning("[TASK] Task execution timed out after %ds", TASK_EXECUTION_TIMEOUT)
            if not response.text:
                response.text = "Some tasks took too long. Please try again."

        elapsed = time.perf_counter() - t0
        logger.info("[TASK] Executed %d tasks in %.2fs (failed: %s)", len(tasks), elapsed, failed_tags or "none")

        if not response.text:
            parts = self._build_conversational_response(
                response.wopens,
                response.plays,
                response.images,
                response.contents,
                response.googlesearches,
                response.youtubesearches,
                response.apps,
                response.system_actions,
            )
            response.text = parts if parts else "All done."

        return response


    def _url_to_display_name(self, url: str) -> str:
        u = (url or "").lower()
        mapping = {
            "facebook.com": "Facebook", "instagram.com": "Instagram", "youtube.com": "YouTube",
            "google.com": "Google", "netflix.com": "Netflix", "twitter.com": "Twitter",
            "x.com": "X", "gmail.com": "Gmail", "whatsapp.com": "WhatsApp",
            "linkedin.com": "LinkedIn", "reddit.com": "Reddit", "discord.com": "Discord",
            "spotify.com": "Spotify", "tiktok.com": "TikTok", "amazon.com": "Amazon",
            "github.com": "GitHub", "wikipedia.org": "Wikipedia", "stackoverflow.com": "Stack Overflow",
            "medium.com": "Medium", "notion.so": "Notion", "figma.com": "Figma",
            "canva.com": "Canva", "zoom.us": "Zoom", "drive.google.com": "Google Drive",
            "graphy.com": "Graphy", "fmhy.net": "FMHY"
        }
        for key, name in mapping.items():
            if key in u:
                return name

        try:
            parsed = urlparse(url)
            domain = (parsed.netloc or parsed.path or "").replace("www.", "").split(".")[0]
            return domain.title() if domain else "the link"

        except Exception:
            return "the link"


    def _build_conversational_response(
        self,
        wopens: List[str],
        plays: List[str],
        images: List[str],
        contents: List[str],
        googlesearches: List[str],
        youtubesearches: List[str],
        apps: Optional[List[dict]] = None,
        system_actions: Optional[List[dict]] = None,
    ) -> str:

        parts = []

        if apps:
            app_names = [a.get("name", a.get("app", "application")) for a in apps if isinstance(a, dict)]
            if app_names:
                if len(app_names) == 1:
                    parts.append(f"I've launched {app_names[0]} for you.")
                else:
                    parts.append(f"I've launched {', '.join(app_names[:-1])} and {app_names[-1]} for you.")

        if wopens:
            names = [self._url_to_display_name(u) for u in wopens]

            if len(names) == 1:
                parts.append(f"I've opened {names[0]} for you.")
            else:
                last = names[-1]
                rest = ", ".join(names[:-1])
                parts.append(f"I've opened {rest} and {last} for you.")

        if system_actions:
            for sa in system_actions:
                act = sa.get("action", "action")
                if act == "lock":
                    parts.append("I've locked your workstation.")
                elif act == "screenshot":
                    parts.append("I've taken a screenshot for you.")
                elif "volume" in act or act == "mute":
                    parts.append("I've adjusted the audio.")

        if plays:
            parts.append("I've started playing that for you.")

        if images:
            count = len(images)
            parts.append(f"I've generated the image{'s' if count > 1 else ''} for you.")

        if contents:
            parts.append("I've written that for you.")

        if googlesearches or youtubesearches:
            parts.append("I've run the search for you.")

        return " ".join(parts) if parts else "Done."

    def _validate_url(self, url: str) -> Optional[str]:

        if not url or len(url) > 2048:
            return None
        u = url.strip()

        if not u.startswith("http"):
            u = "https://" + u

        try:
            parsed = urlparse(u)

            if parsed.scheme not in ("http", "https"):
                logger.warning("[TASK] Rejected non-http URL: %s", u[:50])
                return None
            return u

        except Exception:
            return None

    def _do_launch_app(self, payload: dict) -> Optional[dict]:
        """Launch a local desktop application or system tool on Windows."""
        app_name = (payload.get("app_name", payload.get("message", "")) or "").strip().lower()
        if not app_name:
            return None

        # Clean up query string
        for prefix in ["open ", "launch ", "start ", "run "]:
            if app_name.startswith(prefix):
                app_name = app_name[len(prefix):].strip()

        APP_MAP = {
            "vscode": "code", "code": "code", "vs code": "code", "visual studio code": "code",
            "notepad": "notepad.exe", "text editor": "notepad.exe",
            "calculator": "calc.exe", "calc": "calc.exe",
            "spotify": "spotify:",
            "chrome": "chrome.exe", "google chrome": "chrome.exe",
            "edge": "msedge.exe", "browser": "msedge.exe",
            "cmd": "cmd.exe", "terminal": "cmd.exe", "command prompt": "cmd.exe",
            "powershell": "powershell.exe",
            "explorer": "explorer.exe", "file explorer": "explorer.exe", "files": "explorer.exe",
            "paint": "mspaint.exe",
            "word": "winword.exe", "excel": "excel.exe",
            "taskmgr": "taskmgr.exe", "task manager": "taskmgr.exe",
        }

        target = APP_MAP.get(app_name, app_name)
        try:
            if sys.platform == "win32":
                try:
                    os.startfile(target)
                except Exception:
                    subprocess.Popen([target], shell=True)
            else:
                subprocess.Popen([target], shell=True)

            display_name = target.replace(".exe", "").title()
            logger.info("[TASK] Launched app: %s (target: %s)", app_name, target)
            return {"app": app_name, "target": target, "status": "launched", "name": display_name}

        except Exception as e:
            logger.warning("[TASK] Failed to launch app %s: %s", app_name, e)
            return None

    def _do_system_control(self, payload: dict) -> Optional[dict]:
        """Execute OS-level system actions (lock workstation, screenshot, etc.)."""
        cmd = (payload.get("command", payload.get("action", payload.get("message", ""))) or "").strip().lower()
        if not cmd:
            return None

        try:
            if "lock" in cmd:
                if sys.platform == "win32":
                    ctypes.windll.user32.LockWorkStation()
                    logger.info("[TASK] System control: Workstation locked")
                    return {"action": "lock", "status": "success", "message": "Workstation locked"}
            elif "screenshot" in cmd or "screen shot" in cmd or "snip" in cmd:
                try:
                    from PIL import ImageGrab
                    ts = time.strftime("%Y%m%d_%H%M%S")
                    shot_path = CAMERA_CAPTURES_DIR / f"screenshot_{ts}.png"
                    shot = ImageGrab.grab()
                    shot.save(shot_path)
                    logger.info("[TASK] Saved screenshot to %s", shot_path)
                    return {"action": "screenshot", "status": "success", "file": str(shot_path)}
                except Exception as e:
                    logger.warning("[TASK] Screenshot failed: %s", e)
                    return {"action": "screenshot", "status": "failed", "error": str(e)}

            elif any(k in cmd for k in ["volume", "mute", "unmute", "louder", "quieter", "track", "play", "pause", "skip"]):
                return self._do_media_control(payload)

        except Exception as e:
            logger.warning("[TASK] System control error (%s): %s", cmd, e)

        return None

    def _do_media_control(self, payload: dict) -> Optional[dict]:
        """Execute media key commands (volume up/down, mute, play/pause, next/prev track)."""
        cmd = (payload.get("command", payload.get("action", payload.get("message", ""))) or "").strip().lower()
        if sys.platform != "win32":
            return None

        # Virtual-Key Codes for Media
        VK_VOLUME_MUTE = 0xAD
        VK_VOLUME_DOWN = 0xAE
        VK_VOLUME_UP = 0xAF
        VK_MEDIA_NEXT_TRACK = 0xB0
        VK_MEDIA_PREV_TRACK = 0xB1
        VK_MEDIA_PLAY_PAUSE = 0xCD

        def _press(vk_code):
            ctypes.windll.user32.keybd_event(vk_code, 0, 0, 0)
            ctypes.windll.user32.keybd_event(vk_code, 0, 2, 0)

        if "mute" in cmd:
            _press(VK_VOLUME_MUTE)
            return {"action": "mute", "status": "success"}
        elif "up" in cmd or "increase" in cmd or "louder" in cmd:
            for _ in range(5):
                _press(VK_VOLUME_UP)
            return {"action": "volume_up", "status": "success"}
        elif "down" in cmd or "decrease" in cmd or "lower" in cmd or "quieter" in cmd:
            for _ in range(5):
                _press(VK_VOLUME_DOWN)
            return {"action": "volume_down", "status": "success"}
        elif "next" in cmd or "skip" in cmd:
            _press(VK_MEDIA_NEXT_TRACK)
            return {"action": "next_track", "status": "success"}
        elif "prev" in cmd or "previous" in cmd or "back" in cmd:
            _press(VK_MEDIA_PREV_TRACK)
            return {"action": "prev_track", "status": "success"}
        elif "play" in cmd or "pause" in cmd or "stop" in cmd:
            _press(VK_MEDIA_PLAY_PAUSE)
            return {"action": "play_pause", "status": "success"}

        return None

    def _do_open(self, payload: dict) -> Optional[Any]:
        raw = payload.get("url", payload.get("app_name", payload.get("message", ""))) or ""
        url = raw.strip()

        if not url:
            return None

        # Check if it's a known desktop application request
        clean = url.lower()
        if not clean.startswith("http") and "." not in clean:
            app_result = self._do_launch_app({"app_name": url})
            if app_result:
                return app_result

        return self._validate_url(url)

    def _do_play(self, payload: dict) -> Optional[str]:
        query = (payload.get("query", payload.get("message", "")) or "").strip()[:500]
        if not query:
            return "https://www.youtube.com"
        return f"https://www.youtube.com/results?search_query={quote(query, safe='')}"

    def _do_generate_image(self, payload: dict) -> Optional[tuple]:
        """Returns (pollinations_url, image_bytes) or None on failure."""
        prompt = (payload.get("prompt", payload.get("message", "")) or "").strip()

        if len(prompt) < 3:
            logger.warning("[TASK] Image prompt too short (< 3 chars)")
            return None

        prompt = prompt[:4000]
        t0 = time.perf_counter()

        result = self._generate_pollinations(prompt)

        if result:
            logger.info("[TASK] Pollinations image downloaded in %.2fs", time.perf_counter() - t0)
            return result

        logger.warning("[TASK] Image generation failed")
        return None

    def _generate_pollinations(self, prompt: str) -> Optional[tuple]:
        """Download the generated image and return (url, bytes), or None on failure."""
        import httpx
        encoded_prompt = quote(prompt, safe='')
        api_url = (
            f"https://image.pollinations.ai/prompt/{encoded_prompt}"
            f"?model=flux&width=1024&height=1024&nologo=true&private=true&enhance=true&safe=false"
        )
        logger.info("[TASK] Fetching Pollinations image: %s", api_url[:120])
        try:
            with httpx.Client(timeout=60, follow_redirects=True) as client:
                for attempt in range(3):
                    try:
                        resp = client.get(api_url)
                        content_type = resp.headers.get("content-type", "")
                        if resp.status_code == 200 and resp.content:
                            if "image" in content_type or len(resp.content) > 1000:
                                logger.info("[TASK] Pollinations image fetched (%d bytes)", len(resp.content))
                                return (api_url, resp.content)
                        logger.warning("[TASK] Pollinations attempt %d: status=%d", attempt + 1, resp.status_code)
                    except Exception as e:
                        logger.warning("[TASK] Pollinations attempt %d failed: %s", attempt + 1, e)
                    time.sleep(2)
        except Exception as client_err:
            logger.warning("[TASK] Pollinations client error: %s", client_err)
        return None

    def _do_content(self, payload: dict, chat_history: Optional[List[tuple]] = None) -> Optional[str]:
        """Generates content via Groq, falling back to Local LLM if Groq fails or is rate-limited."""
        prompt = (payload.get("prompt", payload.get("message", "")) or "").strip()

        if not prompt:
            return None

        content_question = f"Write the following. Be thorough and well-structured. Return only the requested content, no preamble.\n\n{prompt}"

        # 1. Primary Provider: Groq
        if self.groq_service:
            try:
                out = self.groq_service.get_response(
                    question=content_question,
                    chat_history=chat_history or [],
                    key_start_index=0,
                )
                if out and len(out.strip()) >= 10:
                    return out
                logger.warning("[TASK] Groq content generation returned short or empty result. Attempting fallback...")
            except Exception as e:
                logger.warning("[TASK] Groq content generation error (%s). Attempting Local LLM fallback...", e)

        # 2. Fallback Provider: Local GGUF LLM
        if self.local_llm_service and self.local_llm_service.is_available():
            try:
                logger.info("[TASK] Falling back to Local LLM for content generation")
                out = self.local_llm_service.get_response(
                    question=content_question,
                    chat_history=chat_history or [],
                )
                if out and len(out.strip()) >= 10:
                    return out
            except Exception as e:
                logger.warning("[TASK] Local LLM fallback error: %s", e)

        return None

    def _do_google_search(self, payload: dict) -> Optional[str]:
        query = (payload.get("query", payload.get("message", "")) or "").strip()[:500]
        if not query:
            return None
        return f"https://www.google.com/search?q={quote(query, safe='')}"

    def _do_youtube_search(self, payload: dict) -> Optional[str]:
        query = (payload.get("query", payload.get("message", "")) or "").strip()[:500]
        if not query:
            return "https://www.youtube.com"
        return f"https://www.youtube.com/results?search_query={quote(query, safe='')}"


