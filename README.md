# D.E.X — Digital Entity eXperience

A personal AI assistant with a modern dark glassmorphic web & desktop interface. DEX runs locally with hybrid **Online** and **Offline** execution modes, offering natural conversational intelligence, high-speed local neural text-to-speech, real-time web search, vision analysis, Windows OS automation, and personal vector memory (RAG).

---

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Configure your `.env`:**
   Add your `GROQ_API_KEY` (and optional `TAVILY_API_KEY`) to `.env`.
3. **Launch DEX:**
   - **Desktop App Mode (Native Window with Animated Splash Loader):**
     ```bash
     python dex.py
     ```
   - **Server / Web Browser Mode:**
     ```bash
     python run.py
     ```
     *(Then open [http://localhost:8000](http://localhost:8000) in your browser)*

---

## What's New & Development Roadmap

Tracking recent updates and roadmap items from [`changes.txt`](changes.txt):

| Feature / Upgrade | Status | Description |
|---|---|---|
| **Kokoro-ONNX Text-to-Speech** | ✅ **Completed** | Fully migrated from Edge-TTS to local **Kokoro-ONNX** for high-quality, zero-latency offline speech synthesis at 24kHz with pre-warmed inference and starter thinking audio. |
| **Local GGUF LLM Support** | ✅ **Completed** | Offline LLM inference for **Qwen**, **Gemma**, and **Llama** GGUF models via `llama-cpp-python` with hardware/GPU offloading and local FAISS vector RAG context. |
| **Ultra-Fast ONNX Embeddings** | ✅ **Completed** | Implemented lightweight ONNX-powered embedding engine (`onnxruntime` + Rust `tokenizers`) for BGE-small, achieving <0.3s cold boots, ~50MB RAM footprint, and bypassing PyTorch overhead. |
| **Dark Glassmorphic UI Redesign** | ✅ **Completed** | Overhauled UI with a deep cosmos palette (`#050510`), glowing violet/cyan accents (`#7c6aef` / `#4ecdc4`), interactive WebGL 3D GLSL shader orb, live PIP camera overlay, and voice interruption. |
| **Native Desktop App & Splash Loader** | ✅ **Completed** | Standalone desktop launcher (`dex.py`) powered by `pywebview` with Windows AppUserModelID taskbar integration, dynamic `.ico` generation, and interactive WebGL 3D orb splash screen (`splash.html`) with real-time health checks. |
| **Advanced OS Automation** | ✅ **Completed** | Native application launching (VS Code, Spotify, Calc, Notepad, Chrome, etc.), Windows media controls (volume, track, play/pause), screen capture, and workstation lock. |
| **Advanced Image Generation Engine** | 🔄 *In Progress / Roadmap* | Currently powered by Pollinations.ai (Flux 1024x1024) with asynchronous background task management; local/advanced generation pipeline planned. |
| **Native Speech-to-Speech (STS) Pipeline** | 🔄 *In Progress / Roadmap* | Currently powered by browser voice recognition + Kokoro neural TTS + voice interruption; direct streaming STS model on roadmap. |

---

## Features

### 1. Hybrid Online & Offline Execution Modes
- **Online Mode**: Powered by high-throughput Groq LLMs (`openai/gpt-oss-120b`, `llama-3.3-70b-specdec`, `openai/gpt-oss-20b`, and `qwen/qwen3.6-27b` for vision) with automatic multi-key rotation and failover.
- **Offline Mode**: Completely independent of external APIs or internet connectivity. Runs local `.gguf` models (e.g. `Qwen3.5-4B-Q4_K_M.gguf`, Gemma 2) stored in `models/llm/` via `llama-cpp-python` with GPU layer offloading (`LOCAL_LLM_N_GPU_LAYERS=-1`) and vector memory retrieval.
- **Dynamic Mode Switching**: Switch between Online and Offline seamlessly at any time from the top-right UI status toggle or the `/api/mode` endpoint.

### 2. Local Kokoro-ONNX Text-to-Speech
- **100% Offline Synthesis**: Uses the high-fidelity Kokoro-ONNX model (`models/kokoro/kokoro.onnx` & `voices.bin`) generating 24,000 Hz crystal-clear audio.
- **Instant Response & Zero Latency**: Pre-warmed graph compilation at server startup ensures sub-second speech generation.
- **Starter Audio Cues**: Pre-generates instant thinking phrases ("One moment please", "On it right now") in `frontend/audio/` for zero verbal latency.
- **Customizable Voices & Speeds**: Supports diverse voice presets (`af_bella`, `af_heart`, `af_nicole`, `am_adam`, `bm_george`, etc.) and playback speed multipliers (`TTS_RATE=+20%`).

### 3. High-Speed Personal Vector Memory (RAG)
- **Ultra-Fast ONNX Embeddings**: Features an optimized ONNX Runtime and `tokenizers` embedding pipeline for `BAAI/bge-small-en-v1.5`, delivering sub-millisecond retrieval with a minimal memory footprint.
- **Knowledge Base & Chats**: Automatically ingests and indexes custom text files in `database/learning_data/*.txt` (`userdata.txt`, `userinterest.txt`, `system_context.txt`) and historical conversation sessions from `database/chats_data/` using FAISS.
- **Seamless PyTorch Fallback**: Automatically falls back to `langchain-huggingface` / `sentence-transformers` if ONNX weights are not present.

### 4. Two-Stage Brain & Advanced OS Task Automation
- **Two-Stage Intent Classifier**:
  - *Stage 1*: Categorizes messages into `general`, `realtime`, `camera`, `task`, or `mixed` intents with context memory.
  - *Stage 2*: Extracts clean task parameters and arguments without preamble.
- **Desktop Application Launcher**: Launches local software on Windows (e.g., VS Code, Spotify, Notepad, Calculator, Google Chrome, Microsoft Edge, File Explorer, Terminal, Task Manager).
- **Windows System & Media Controls**:
  - Control volume (increase, decrease, mute/unmute).
  - Media playback controls (play/pause, next track, previous track).
  - Workstation lock (`LockWorkStation`).
  - Native desktop screenshot capture saved directly to `database/camera_captures/`.
- **Web & Media Actions**: Direct YouTube video and music playback, automated Google and YouTube searches, and website opening.
- **Asynchronous Task Queue**: Background task runner with live status polling and image output serving (`/tasks/{task_id}`).

### 5. Vision & Live Camera Analysis
- Connects to your live webcam or takes photo snapshots.
- Analyzes visual scenes, objects, text/OCR, products, and spatial positioning using vision LLMs (`qwen/qwen3.6-27b` / `llama-3.2-11b-vision-preview`).
- Includes a live Picture-in-Picture (PIP) movable and resizable camera preview window in the web UI.

### 6. Modern Dark Glassmorphic Interface & Native Desktop App
- **Desktop App Launcher (`dex.py`)**: Standalone window wrapped with `pywebview`, custom Windows AppUserModelID taskbar icon, automatic background server lifecycle management, and graceful exit handling.
- **Interactive Startup Splash Screen (`splash.html`)**: Compact animated WebGL 3D GLSL shader orb, live backend healthcheck polling, dynamic multi-stage loading progress bar, and smooth transition animations.
- **Aesthetic**: Deep space dark glassmorphic palette (`#050510` background, `#0a0a1c` panels with 32px backdrop blur, violet `#7c6aef` & cyan `#4ecdc4` accents).
- **Interactive 3D Orb**: WebGL canvas running custom GLSL shaders with Simplex 3D noise animations that react dynamically to thinking, listening, and speaking states.
- **Sidebars & Panels**: Live Activity flow sidebar, real-time Tavily search result inspector, and full settings modal.
- **Voice Interruption**: Speak at any time to interrupt the assistant's speech output and immediately begin capturing your next command.

---

## Setup & Installation

### Prerequisites

- Python 3.10 or newer
- [Groq API Key](https://console.groq.com) (for Online mode)
- (Optional) [Tavily API Key](https://tavily.com) (for live web search in Realtime mode)
- Kokoro ONNX model files placed in `models/kokoro/` (`kokoro.onnx` & `voices.bin`)
- (Optional) Local `.gguf` model file placed in `models/llm/` (for Offline mode, e.g. `Qwen3.5-4B-Q4_K_M.gguf` or Gemma)

### Step-by-Step Installation

1. **Clone the repository and enter the directory**:
   ```bash
   cd DEX
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Download Model Assets**:
   - Ensure `kokoro.onnx` and `voices.bin` are placed in `models/kokoro/`.
   - *(Optional)* Place your ONNX embedding model files (`model.onnx`, `tokenizer.json`) in `models/embed-model/`.
   - *(Optional)* Place your desired local GGUF model (e.g. Qwen 2.5/3.5, Gemma 2, Llama 3) in `models/llm/`.

4. **Configure Environment Variables**:
   Create or edit your `.env` file in the root folder:
   ```env
   # API Keys
   GROQ_API_KEY=gsk_your_primary_groq_key
   GROQ_API_KEY_2=gsk_your_backup_key_1
   GROQ_API_KEY_3=gsk_your_backup_key_2
   TAVILY_API_KEY=tvly-your_tavily_key

   # Model Selection
   GROQ_MODEL=openai/gpt-oss-120b
   GROQ_BRAIN_MODEL=openai/gpt-oss-20b
   INTENT_CLASSIFY_MODEL=openai/gpt-oss-20b
   GROQ_VISION_MODEL=qwen/qwen3.6-27b

   # Text-to-Speech (Kokoro-ONNX)
   KOKORO_VOICE=af_bella
   TTS_RATE=+20%

   # Local Offline LLM Settings
   DEX_MODE_DEFAULT=online
   LOCAL_LLM_MODEL_PATH=
   LOCAL_LLM_N_GPU_LAYERS=-1
   LOCAL_LLM_N_CTX=4096

   # Personalization
   ASSISTANT_NAME=Dex
   DEX_USER_TITLE=Sir
   DEX_OWNER_NAME=Your Name
   ```

5. **Launch DEX**:
   - **Launch as a Native Desktop App:**
     ```bash
     python dex.py
     ```
   - **Launch as a Web / Backend Server:**
     ```bash
     python run.py
     ```
     *(Open [http://localhost:8000](http://localhost:8000) in your web browser)*

---

## Project Structure

```
DEX/
├── dex.py                        # Desktop GUI launcher (PyWebView + Splash Screen + Process Manager)
├── run.py                        # Backend server entry point & Uvicorn runner
├── config.py                     # Global configuration, paths, and system prompts
├── requirements.txt              # Project Python dependencies
├── changes.txt                   # Upgrade roadmap & change tracking log
├── .env                          # Environment variables & API keys
│
├── frontend/                     # Web & Desktop UI (HTML, CSS, JS, WebGL — no build step)
│   ├── index.html                # Main chat & multimodal assistant interface
│   ├── splash.html               # Desktop startup loading screen with WebGL 3D orb
│   ├── viewer.html               # Standalone media and document viewer
│   ├── style.css                 # Dark glassmorphic stylesheet & CSS variables
│   ├── script.js                 # SSE streaming client, voice handler, audio player
│   ├── orb.js                    # WebGL 3D GLSL shader animated orb
│   ├── img/                      # Branding assets & dynamic Windows .ico generator
│   └── audio/                    # Pre-generated starter thinking audio MP3 clips
│
├── app/                          # Backend API & Core Services (FastAPI)
│   ├── main.py                   # API endpoints, SSE streams, middleware & mounts
│   ├── models.py                 # Pydantic request & response schemas
│   ├── generate_thinking_audio.py# Startup Kokoro audio phrase pre-generator
│   ├── services/
│   │   ├── brain_service.py      # Two-stage intent classification & task extractor
│   │   ├── chat_service.py       # Conversation orchestrator & mode manager
│   │   ├── decision_types.py     # Intent constants & category definitions
│   │   ├── groq_service.py       # Groq client with key rotation fallback
│   │   ├── local_llm_service.py  # Local GGUF execution engine (llama-cpp-python)
│   │   ├── onnx_embed_service.py # Fast ONNX & Tokenizers embedding engine
│   │   ├── realtime_service.py   # Tavily web search synthesis + Groq LLM
│   │   ├── task_executor.py      # OS app launcher, media controls, system tasks
│   │   ├── task_manager.py       # Async task queue & background job tracker
│   │   ├── tts_service.py        # Local Kokoro-ONNX speech synthesis service
│   │   ├── vector_store.py       # FAISS vector database & memory store
│   │   └── vision_service.py     # Camera & vision frame analyzer
│   └── utils/
│       ├── key_rotation.py       # Round-robin API key rotation state manager
│       ├── logger.py             # File and console logging setup
│       ├── retry.py              # Exponential backoff retry utility
│       └── time_info.py          # Dynamic system time & date injection
│
├── models/                       # Local Weights & Assets
│   ├── kokoro/                   # Kokoro ONNX model (kokoro.onnx, voices.bin)
│   ├── llm/                      # Local GGUF models (e.g. Qwen3.5-4B-Q4_K_M.gguf)
│   └── embed-model/              # Local ONNX embedding weights & tokenizers
│
└── database/                     # Automatically generated data directory
    ├── learning_data/            # Personal memory text files (.txt)
    ├── chats_data/               # Persistent JSON chat session logs
    ├── vector_store/             # FAISS vector index files
    └── camera_captures/          # Camera snapshots & desktop screenshots
```

---

## Configuration Reference

| Variable | Required | Default | Description |
|---|---|---|---|
| `GROQ_API_KEY` | Yes (Online) | — | Primary Groq API key |
| `GROQ_API_KEY_2`, `_3`, ... | No | — | Backup keys for automatic rotation & rate limit bypass |
| `TAVILY_API_KEY` | No | — | Tavily API key for live internet search in Realtime mode |
| `GROQ_MODEL` | No | `openai/gpt-oss-120b` | Main Groq chat model |
| `GROQ_BRAIN_MODEL` | No | `openai/gpt-oss-20b` | Brain task extractor model |
| `INTENT_CLASSIFY_MODEL` | No | `openai/gpt-oss-20b` | Stage 1 intent classifier model |
| `GROQ_VISION_MODEL` | No | `qwen/qwen3.6-27b` | Vision model for camera analysis |
| `DEX_MODE_DEFAULT` | No | `online` | Default execution mode (`online` or `offline`) |
| `LOCAL_LLM_MODEL_PATH` | No | — | Explicit path to a local `.gguf` model file |
| `LOCAL_LLM_N_GPU_LAYERS` | No | `-1` | Number of GPU layers for llama-cpp (-1 for all) |
| `LOCAL_LLM_N_CTX` | No | `4096` | Context size for local LLM |
| `KOKORO_VOICE` | No | `af_bella` | Voice ID for Kokoro TTS (`af_bella`, `af_heart`, `am_adam`, etc.) |
| `TTS_RATE` / `TTS_SPEED` | No | `+20%` / `1.0` | Text-to-Speech speed modifier |
| `TASK_EXECUTION_TIMEOUT` | No | `30` | Max execution timeout (seconds) for background tasks |
| `VISION_MAX_IMAGE_BYTES` | No | `5000000` | Max camera snapshot size in bytes |
| `ASSISTANT_NAME` | No | `Dex` | Assistant persona name |
| `DEX_USER_TITLE` | No | `Sir` | Honorific for addressing the user |
| `DEX_OWNER_NAME` | No | — | User's preferred name |

---

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `GET /` | GET | Redirects to `/app/` web interface |
| `GET /api` | GET | API overview and available endpoint listing |
| `GET /health` | GET | Comprehensive system health check for all core services |
| `GET /api/mode` | GET | Get current execution mode (`online` / `offline`) and local LLM status |
| `POST /api/mode` | POST | Switch execution mode (`{"mode": "online"}` or `{"mode": "offline"}`) |
| `POST /chat/dex/stream` | POST | Unified Dex endpoint: 2-stage classification, routing, and SSE response streaming |
| `POST /chat/stream` | POST | General mode streaming response |
| `POST /chat/realtime/stream` | POST | Realtime mode web search + streaming response |
| `POST /chat` | POST | General mode non-streaming response |
| `POST /chat/realtime` | POST | Realtime mode non-streaming response |
| `GET /chat/history/{session_id}` | GET | Fetch chronological message history for a session |
| `GET /tasks/{task_id}` | GET | Query status and result of an asynchronous background task |
| `GET /tasks/{task_id}/image` | GET | Serve generated image bytes for a completed task |
| `POST /tts` | POST | Synthesize input text to a WAV audio stream via Kokoro-ONNX |

---

## Technologies

| Technology | Purpose |
|---|---|
| **PyWebView** | Lightweight, native desktop GUI application window and splash runner |
| **FastAPI & Uvicorn** | High-performance asynchronous Python backend server and SSE streaming |
| **Groq AI** | Ultra-fast cloud LLM inference (`openai/gpt-oss-120b`, `llama-3.3-70b`, `qwen3.6-27b`) |
| **llama-cpp-python** | Local GGUF model execution (Qwen, Gemma, Llama) with GPU layer offloading |
| **Kokoro-ONNX & SoundFile** | High-fidelity 24kHz local offline Text-to-Speech |
| **ONNX Runtime & Tokenizers** | Sub-millisecond local embedding engine (`BAAI/bge-small-en-v1.5`) |
| **FAISS** | Fast local vector similarity search for personal memory (RAG) |
| **Tavily** | Real-time AI web search engine |
| **Pollinations.ai (Flux)** | High-resolution image generation |
| **WebGL & GLSL** | Real-time 3D procedural shader orb UI & splash loader |

---

## Contributors

- **Deepanshu Mehar** — Project Lead & Systems Developer
- **Digesh Yadav** — UI/UX Developer & Software Tester
- **Ayush Barik** — Researcher & Model Optimization Engineer
- **Indra Kumar Sahu** — Prompt Engineer & Documentation Lead