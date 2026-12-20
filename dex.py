import json
import subprocess
import sys
import threading
import time
from pathlib import Path
import urllib.error
import urllib.request
import webview

# Set Windows AppUserModelID so taskbar displays DEX icon and groupings cleanly
if sys.platform == "win32":
    try:
        import ctypes
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("dex.assistant.desktop")
    except Exception:
        pass

URL = "http://127.0.0.1:8000"
HEALTH_URL = "http://127.0.0.1:8000/health"
SPLASH_FILE = Path(__file__).parent / "frontend" / "splash.html"
IMG_DIR = Path(__file__).parent / "frontend" / "img"
MAX_STARTUP_TIMEOUT = 60.0


def get_app_icon() -> str | None:
    """Finds or generates a Windows-compatible .ico icon in frontend/img."""
    if not IMG_DIR.exists():
        return None

    # Check for existing .ico file first
    for f in IMG_DIR.glob("*.ico"):
        return str(f.resolve())

    # If only .png exists, automatically build a valid Windows Vista+ .ico on the fly
    for png_file in IMG_DIR.glob("*.png"):
        try:
            ico_file = png_file.with_suffix(".ico")
            png_data = png_file.read_bytes()
            import struct

            header = struct.pack("<HHH", 0, 1, 1)
            entry = struct.pack("<BBBBHHII", 0, 0, 0, 0, 1, 32, len(png_data), 22)
            ico_file.write_bytes(header + entry + png_data)
            return str(ico_file.resolve())
        except Exception:
            pass

    return None

# Window sizing
SPLASH_WIDTH, SPLASH_HEIGHT = 520, 380
MAIN_WIDTH, MAIN_HEIGHT = 1280, 800


def start_server():
    return subprocess.Popen([sys.executable, "run.py"])


server = start_server()

# Load splash HTML via file URL so relative resources like orb.js resolve cleanly
splash_url = SPLASH_FILE.as_uri() if SPLASH_FILE.exists() else None

window = webview.create_window(
    "DEX",
    url=splash_url,
    width=SPLASH_WIDTH,
    height=SPLASH_HEIGHT,
    resizable=True,
    background_color="#050510",
)


def update_status(text):
    window.evaluate_js(f"updateStatus({text!r});")


def update_progress(percent):
    window.evaluate_js(f"updateProgress({percent:.2f});")


def check_server_health():
    """Returns True if the backend server is online and healthy."""
    try:
        req = urllib.request.Request(HEALTH_URL, headers={"User-Agent": "DEX-Launcher"})
        with urllib.request.urlopen(req, timeout=1.0) as response:
            if response.status == 200:
                data = json.loads(response.read().decode("utf-8"))
                return data.get("status") == "healthy"
    except (urllib.error.URLError, TimeoutError, ConnectionRefusedError, Exception):
        return False
    return False


def loading_screen():
    stages = [
        (0.0, "Starting DEX..."),
        (1.5, "Starting local server..."),
        (3.5, "Loading vector store & memory..."),
        (10.0, "Initializing Groq & AI modules..."),
        (15.0, "Connecting speech & voice services..."),
        (20.0, "Finalizing DEX modules..."),
    ]

    start_time = time.perf_counter()
    server_ready = False

    while True:
        elapsed = time.perf_counter() - start_time

        # Check if the server process exited unexpectedly
        if server.poll() is not None:
            update_status("Error: Server process terminated unexpectedly.")
            return

        # Check if the server has started up and is healthy
        if check_server_health():
            server_ready = True
            break

        # Check for timeout
        if elapsed >= MAX_STARTUP_TIMEOUT:
            update_status("Error: Server startup timed out.")
            return

        # Smooth progress: asymptotically moves toward 90% while waiting
        progress = min(88.0, (1 - 2 ** (-elapsed / 6.0)) * 90.0)
        update_progress(progress)

        # Update textual status stage based on elapsed time
        for timestamp, text in reversed(stages):
            if elapsed >= timestamp:
                update_status(text)
                break

        time.sleep(0.2)

    if server_ready:
        update_progress(100)
        update_status("DEX ready.")

        # Trigger exit animation in splash.html
        try:
            window.evaluate_js("startExitAnimation();")
        except Exception:
            pass

        time.sleep(0.35)

        # Resize to workspace size and load main web interface
        try:
            window.resize(MAIN_WIDTH, MAIN_HEIGHT)
        except Exception:
            pass

        window.load_url(URL)


def cleanup_server():
    """Ensure complete process tree shutdown on exit."""
    try:
        if server.poll() is None:
            if sys.platform == "win32":
                subprocess.run(
                    ["taskkill", "/F", "/T", "/PID", str(server.pid)],
                    capture_output=True,
                )
            else:
                server.terminate()
                server.wait(timeout=3)
    except Exception:
        try:
            server.kill()
        except Exception:
            pass


threading.Thread(target=loading_screen, daemon=True).start()

is_debug = "--debug" in sys.argv or "--dev" in sys.argv
app_icon = get_app_icon()

try:
    webview.start(debug=is_debug, icon=app_icon)
finally:
    cleanup_server()