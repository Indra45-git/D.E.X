# D.E.X — Digital Entity eXperience: A Hybrid Online–Offline Multimodal AI Assistant with Local Neural Speech, ONNX Vector Memory, and Windows OS Automation

**A B.Tech Final-Year Project Thesis**  
*Submitted in partial fulfillment of the requirements for the award of the degree of*  
**Bachelor of Technology (B.Tech) in Computer Science and Engineering**

| Project Metadata | Details |
|---|---|
| **Project Title** | D.E.X — Digital Entity eXperience |
| **Type of Project** | Software (AI Systems, Full-Stack Desktop & Web Application) |
| **Institution / Department** | `[TO BE PROVIDED]` — Department of Computer Science and Engineering |
| **Academic Session** | `[TO BE PROVIDED]` |
| **Project Supervisor / Guide** | `[TO BE PROVIDED]` |
| **Project Contributors** | **Deepanshu Mehar** (Project Lead & Systems Developer), **Digesh Yadav** (UI/UX Developer & Software Tester), **Ayush Barik** (Researcher & Model Optimization Engineer), **Indra Kumar Sahu** (Prompt Engineer & Documentation Lead) — `[Roll Numbers: TO BE PROVIDED]` |
| **Repository Location** | `d:\PROJECTS\DEX` |

---

## Preliminary Sections

### Abstract and Type of Project (Software)

**Type of Project:** Software Engineering — Hybrid Cloud-Edge Multimodal Conversational AI Assistant, Desktop Automation System, and Retrieval-Augmented Generation (RAG) Platform.

**Abstract:**  
Conventional desktop and web virtual assistants frequently rely on monolithic cloud architectures, introducing elevated response latency, external API dependency, vendor lock-in, and privacy concerns when handling personal user context. Conversely, purely local AI assistants often lack real-time web grounding, low-latency multi-billion-parameter reasoning, and cohesive multimodal interaction across text, voice, vision, and operating system control. To bridge this divide, this thesis presents the design, architecture, implementation, and empirical evaluation of **D.E.X (Digital Entity eXperience)**, a hybrid online–offline personal AI assistant engineered for Windows workstations with a responsive glassmorphic web and native desktop interface.

D.E.X integrates an asynchronous Python FastAPI backend (`app/main.py`) with a zero-build HTML5/CSS3/JavaScript/WebGL frontend (`frontend/`) wrapped inside a native PyWebView desktop shell (`dex.py`). At its cognitive core, a **Two-Stage Unified Brain** (`BrainService`) classifies incoming user utterances into five mutually exclusive routing categories (`general`, `realtime`, `camera`, `task`, and `mixed`) and extracts structured multi-intent payloads using few-shot LLM prompting backed by deterministic rule-based fallbacks. In **Online Mode**, D.E.X routes reasoning and multimodal vision analysis through Groq-hosted models (`openai/gpt-oss-120b`, `openai/gpt-oss-20b`, and `qwen/qwen3.8-27b` / `qwen/qwen3.6-27b`) protected by multi-key rotation and retry logic, augmented with live Tavily web search synthesis (`RealtimeGroqService`). In **Offline Mode**, the system executes quantized GGUF language models locally via `llama-cpp-python` (`LocalLlmService`) with configurable GPU layer offloading.

To ensure personalized, low-latency operation across both modes, D.E.X constructs a local **FAISS vector store** (`VectorStoreService`) powered by a custom **ONNX Runtime + Rust Tokenizers** pipeline (`OnnxEmbeddings`) running `BAAI/bge-small-en-v1.5` (384-dimensional normalized embeddings) with MD5 disk-cache validation, indexing personal knowledge files (`database/learning_data/*.txt`) and persistent JSON chat histories (`database/chats_data/*.json`). For auditory interaction, D.E.X migrates away from cloud-dependent Edge-TTS to pre-warmed local **Kokoro-ONNX neural text-to-speech synthesis** (`24,000 Hz` WAV output) paired with parallel Server-Sent Events (SSE) sentence buffering, pre-generated starter audio cues, client-side Web Speech recognition, and barge-in voice interruption. Additional capabilities include live Picture-in-Picture (PIP) webcam capture and vision analysis, Windows OS task automation (application launching, workstation lock, screenshot capture, and Win32 media key control), and an asynchronous background job queue (`TaskManager`) supporting long-form content writing and Flux image generation via Pollinations.ai.

Software sizing and cost estimation are rigorously analyzed using both Albrecht Design Function Points (`184.68 DFP`, projecting `9.234 KLOC` and `24.77 Person-Months` under Basic COCOMO Organic mode) and actual Delivered Source Lines of Code (`8,976 SLOC` or `8.976 KLOC` across 32 source files, 29 non-empty, yielding `24.04 Person-Months` and a `-2.93%` effort/cost variation). Alpha testing combining 20 isolated unit test cases (18 passed, 2 real defect findings documented) and observed runtime execution logs (`logs.txt`) validates core routing, retrieval, persistence, and streaming latency (`704 ms` primary classification, `8 ms` FAISS vector retrieval, `1.029 s` time-to-first-token, and `1.82 s` end-to-end stream completion), while transparently reporting existing constraints and future enhancement pathways.

---

### Table of Contents

- **Preliminary Sections**
  - Abstract and Type of Project (Software)
  - Table of Contents
  - List of Tables
  - List of Figures
  - List of Abbreviations/Symbols
- **Chapter 1: Software Project Development Process Model Used**
  - Identification of the Software Development Process Model
  - Explanation of the Selected Model
  - Justification for Its Selection
  - Application of the Development Model to the Project
  - Software Development Lifecycle Diagram
- **Chapter 2: Project's Process Documentation**
  - 2.1 Introduction
    - Project Background and Overview
    - Motivation and Significance
    - Literature Review and Research Gap
    - Project Objectives
    - Expected Outcome of the Project
- **Chapter 3: Inception Phase**
  - 3.1 Initial Description of Problem
  - 3.2 Software Requirement Specification (SRS)
    - 3.2.1 Non-Functional Requirements
    - 3.2.2 Functional Requirements
    - 3.2.3 Performance Requirements
  - 3.3 Security Features
  - 3.4 Reliability
  - 3.5 Cost Estimation Using DFP
- **Chapter 4: Elaboration Phase (Detailed Design)**
  - 4.1 Object Model
    - 4.1.1 Object Classes
    - 4.1.2 Data Dictionary
    - 4.1.3 Association Between Classes
    - 4.1.4 Simplifying Object Classes Using Inheritance
    - 4.1.5 Grouping Classes into Modules
    - 4.1.6 Object Diagram
  - 4.2 Dynamic Model
    - 4.2.1 Scenario (Project Interaction Sequence)
    - 4.2.2 Event Flow Diagram (EFD)
    - 4.2.3 State Diagram (SD) for Each Applicable Class
  - 4.3 Functional Model
    - 4.3.1 Identification of Input/Output Values
    - 4.3.2 Data Flow Diagrams (DFD)
    - 4.3.3 Identification of Constraints
  - 4.4 Database Design
    - 4.4.1 Schema Definitions
    - 4.4.2 Normalization
    - 4.4.3 Entity-Relationship (E-R) Diagram
- **Chapter 5: Construction Phase**
  - 5.1 CASE Tools Used to Design
  - 5.2 Coding Languages and Operating Systems Used
  - 5.3 Database Connectivity Procedure
  - 5.4 Code Description
  - 5.5 Input/Output Interface
- **Chapter 6: Transition Phase**
  - 6.1 Report of Alpha Testing
  - 6.2 DSLOC and Cost Estimation Using DSLOC
  - 6.3 Cost Variation Between DFP and DSLOC
- **Chapter 7: Limitations and Future Enhancement**
- **Chapter 8: Conclusions**
- **Bibliography/References**

---

### List of Tables

| Table No. | Title |
|---|---|
| **Table 1.1** | Evolution of Architectural Increments from GlaDOS Prototype to D.E.X |
| **Table 1.2** | Mapping of Unified Process Phases to D.E.X Implementation Milestones |
| **Table 2.1** | Comparative Summary of Literature Review and Research Gaps |
| **Table 3.1** | Minimum and Recommended Hardware Requirements |
| **Table 3.2** | Software Stack, Runtime Engines, and Package Dependencies |
| **Table 3.3** | HTTP, SSE, and OS Communication Interfaces |
| **Table 3.4** | Identification of D.E.X Subsystems and Source Modules |
| **Table 3.5** | Static Performance Parameters and System Boundaries |
| **Table 3.6** | Dynamic Performance Targets and Observed Runtime Telemetry |
| **Table 3.7** | Function Point Component Identification and Complexity Classification |
| **Table 3.8** | Unadjusted Function Points (UFP) Computation Table |
| **Table 3.9** | General System Characteristics (GSC) and Degree of Influence Assessment |
| **Table 3.10** | DFP-Based Size, Effort, Schedule, and Cost Estimation Summary |
| **Table 4.1** | Data Dictionary — Backend Service Classes, Data Models, and Utilities |
| **Table 4.2** | Data Dictionary — Frontend JavaScript Classes (`orb.js` and `script.js`) |
| **Table 4.3** | Inter-Class Association and Dependency Relationships |
| **Table 4.4** | Package and Module Grouping Across D.E.X |
| **Table 4.5** | Primary System Input and Output Value Specifications |
| **Table 4.6** | Functional Dependencies Among Level 1 DFD Processes |
| **Table 4.7** | Validation, Operational, and Architectural Constraints |
| **Table 4.8** | Storage Schema Definitions Across Disk, Vector Index, In-Memory, and Client Stores |
| **Table 4.9** | Normalization Mapping of D.E.X Logical Entities (1NF through 3NF/BCNF) |
| **Table 5.1** | CASE Tools, Runtime Inspectors, and Development Utilities |
| **Table 5.2** | Programming Languages, Frameworks, and Operating Systems |
| **Table 5.3** | Configuration Variables Defined in `.env` and `config.py` |
| **Table 5.4** | Summary of Frontend Input and Output Mechanisms |
| **Table 6.1** | Executed Alpha Unit Test Suite Results (`alpha_tests.py`) |
| **Table 6.2** | Observed Runtime Integration Telemetry from `logs.txt` |
| **Table 6.3** | Proposed Full-Stack Integration and UI Test Cases (Pending Live Harness Execution) |
| **Table 6.4** | Module-Wise Delivered Source Lines of Code (DSLOC) Inventory |
| **Table 6.5** | Language-Wise and Subsystem-Wise DSLOC Distribution |
| **Table 6.6** | DSLOC-Based Basic COCOMO Effort, Duration, and Cost Calculation |
| **Table 6.7** | Comparative Cost and Effort Analysis Between DFP and DSLOC |

---

### List of Figures

| Figure No. | Title |
|---|---|
| **Figure 1.1** | Iterative and Incremental Unified Process SDLC Model for D.E.X |
| **Figure 2.1** | High-Level Layered System Architecture of D.E.X |
| **Figure 3.1** | D.E.X System Boundary Diagram for Function Point Identification |
| **Figure 4.1** | UML Class Diagram of D.E.X Backend Services and Data Models |
| **Figure 4.2** | Object Diagram Snapshot of Runtime Singletons and Active Session State |
| **Figure 4.3** | Sequence Diagram for Unified Multimodal Request (`POST /chat/dex/stream`) |
| **Figure 4.4** | Event Flow Diagram (EFD) for Real-Time SSE Activity and Audio Dispatch |
| **Figure 4.5** | State Diagram for `TaskEntry` (Background Asynchronous Job Lifecycle) |
| **Figure 4.6** | State Diagram for `ChatService` Session Persistence and Execution Mode |
| **Figure 4.7** | State Diagram for Frontend Client Streaming, Voice, and Camera Controller |
| **Figure 4.8** | Level 0 Data Flow Diagram (Context Diagram) of D.E.X |
| **Figure 4.9** | Level 1 Data Flow Diagram of D.E.X Core Subsystems |
| **Figure 4.10** | Level 2 Data Flow Diagram for Two-Stage Brain Routing and Hybrid RAG Inference |
| **Figure 4.11** | Entity-Relationship (E-R) Diagram of D.E.X Persistent and Volatile Data Stores |
| **Figure 5.1** | Kokoro-ONNX Sentence-Buffered Parallel Inline TTS Execution Pipeline |
| **Figure 6.1** | Comparative Visualization of DFP vs. DSLOC Size, Effort, and Cost Estimates |

---

### List of Abbreviations/Symbols

| Abbreviation / Symbol | Full Form / Definition |
|---|---|
| **1NF / 2NF / 3NF** | First / Second / Third Normal Form |
| **API** | Application Programming Interface |
| **ASGI** | Asynchronous Server Gateway Interface |
| **BAAI** | Beijing Academy of Artificial Intelligence |
| **BCNF** | Boyce–Codd Normal Form |
| **BGE** | BAAI General Embedding (`BAAI/bge-small-en-v1.5`) |
| **CASE** | Computer-Aided Software Engineering |
| **CLI** | Command-Line Interface |
| **COCOMO** | Constructive Cost Model |
| **CORS** | Cross-Origin Resource Sharing |
| **CPU** | Central Processing Unit |
| **CSS** | Cascading Style Sheets |
| **D.E.X** | Digital Entity eXperience |
| **DFD** | Data Flow Diagram |
| **DFP** | Design Function Points |
| **DI** | Dependency Injection |
| **DOM** | Document Object Model |
| **DSLOC** | Delivered Source Lines of Code |
| **EFD** | Event Flow Diagram |
| **EI** | External Input (Function Point Component) |
| **EIF** | External Interface File (Function Point Component) |
| **EO** | External Output (Function Point Component) |
| **EQ** | External Inquiry (Function Point Component) |
| **E-R** | Entity-Relationship |
| **FAISS** | Facebook AI Similarity Search |
| **FP** | Function Point |
| **GGUF** | GPT-Generated Unified Format (Quantized Local LLM Weight Format) |
| **GLSL** | OpenGL Shading Language |
| **GPU** | Graphics Processing Unit |
| **GSC** | General System Characteristic |
| **GUI** | Graphical User Interface |
| **HTML** | HyperText Markup Language |
| **HTTP / HTTPS** | HyperText Transfer Protocol / Secure |
| **IDE** | Integrated Development Environment |
| **IEEE** | Institute of Electrical and Electronics Engineers |
| **IFPUG** | International Function Point Users Group |
| **ILF** | Internal Logical File (Function Point Component) |
| **IPC** | Inter-Process Communication |
| **JSON** | JavaScript Object Notation |
| **KLOC** | Kilo (Thousand) Lines of Code |
| **LLM** | Large Language Model |
| **MD5** | Message-Digest Algorithm 5 |
| **MIME** | Multipurpose Internet Mail Extensions |
| **MP3** | MPEG-1 Audio Layer III |
| **ONNX** | Open Neural Network Exchange |
| **OS** | Operating System |
| **PIL** | Python Imaging Library (Pillow `ImageGrab`) |
| **PIP** | Picture-in-Picture |
| **PM** | Person-Month |
| **RAG** | Retrieval-Augmented Generation |
| **REST** | Representational State Transfer |
| **RGB / RGBA** | Red, Green, Blue / Red, Green, Blue, Alpha |
| **SD** | State Diagram |
| **SLOC** | Source Lines of Code |
| **SRS** | Software Requirement Specification |
| **SSE** | Server-Sent Events |
| **STT** | Speech-to-Text |
| **STS** | Speech-to-Speech |
| **TDEV** | Time to Develop (Schedule Duration in Months) |
| **TDI** | Total Degree of Influence |
| **TTFT** | Time To First Token |
| **TTS** | Text-to-Speech |
| **UFP** | Unadjusted Function Points |
| **UI / UX** | User Interface / User Experience |
| **UML** | Unified Modeling Language |
| **URL** | Uniform Resource Locator |
| **UUID** | Universally Unique Identifier |
| **VAF** | Value Adjustment Factor |
| **VLM** | Vision Language Model |
| **WAV** | Waveform Audio File Format |
| **WebGL** | Web Graphics Library |
| **Win32** | Windows 32-bit / 64-bit Application Binary Interface (`user32`, `shell32`) |
| **YIQ** | Luminance (Y), In-phase (I), Quadrature (Q) Color Space |

---

## Chapter 1: Software Project Development Process Model Used

### Identification of the Software Development Process Model

The **D.E.X (Digital Entity eXperience)** software system was engineered using an **Iterative and Incremental Development Process Model structured across Unified Process (UP) Lifecycle Phases**—specifically **Inception**, **Elaboration**, **Construction**, and **Transition**—with evolutionary prototyping carried forward from an earlier predecessor prototype (`GlaDOS`) documented in [changes.txt](file:///d:/PROJECTS/DEX/changes.txt).

Rather than attempting a rigid, single-pass Waterfall specification for rapidly evolving AI inference engines, multimodal streaming protocols, and neural speech models, D.E.X was constructed through successive, independently verifiable architectural increments. Each increment delivered working, testable software capabilities while refining latency budgets, hardware footprint, and user interface responsiveness.

### Explanation of the Selected Model

The Iterative and Incremental Unified Process model combines two complementary software engineering paradigms:

1. **Phase-Gate Discipline (Unified Process Structure):** Work progresses sequentially through four macro-level engineering phases:
   - **Inception:** Problem formulation, architectural boundary definition, Software Requirement Specification (SRS), risk identification (e.g., cloud API rate limits and cold-boot PyTorch overhead), and preliminary size/cost estimation via Design Function Points (DFP).
   - **Elaboration:** Detailed object-oriented design, class decomposition, dependency injection architecture, dynamic interaction modeling (SSE sequences, state machines), functional data-flow modeling, and persistent schema design.
   - **Construction:** Incremental coding, integration of local ONNX neural models, client-side WebGL rendering, FastAPI routing, and configuration management.
   - **Transition:** Alpha testing of backend modules, runtime telemetry verification, Delivered Source Lines of Code (DSLOC) measurement, cost variance auditing, and deployment packaging (`dex.py`).

2. **Iterative and Incremental Delivery Inside Construction:** Within the Construction phase, features are developed in focused, prioritized increments. Each cycle spans requirement refinement, service module implementation, integration with `ChatService` and `app/main.py`, and empirical validation against `logs.txt` or `test.py` before launching the next enhancement.

### Justification for Its Selection

The Iterative and Incremental Unified Process model is technically optimal for D.E.X for five concrete reasons rooted in the project's engineering characteristics:

1. **Rapidly Evolving AI Model Ecosystem:** D.E.X integrates multiple heterogeneous inference backends—Groq cloud LLMs, local GGUF quantized weights (`llama-cpp-python`), ONNX Runtime embeddings (`BAAI/bge-small-en-v1.5`), Kokoro-ONNX speech synthesis, Tavily web search, and Pollinations.ai Flux image generation. Iterative cycles allowed individual inference providers to be swapped or upgraded (e.g., migrating from `edge-tts` to `kokoro-onnx` and from PyTorch `HuggingFaceEmbeddings` to `OnnxEmbeddings`) without destabilizing the core REST/SSE API contract.
2. **Continuous Latency and Resource Optimization:** Early benchmarks with heavy PyTorch imports and cloud TTS introduced multi-second cold-start and speech-playback delays. An incremental model enabled targeted profiling (`[TIMING]` instrumentation in `app/main.py`, `groq_service.py`, and `vector_store.py`) and subsequent optimization passes (MD5 cache signatures for FAISS, pre-warmed Kokoro graphs, and starter audio pre-loading).
3. **Evolutionary Migration from Legacy Prototype (`GlaDOS`):** As recorded in [changes.txt](file:///d:/PROJECTS/DEX/changes.txt#L11-L26), D.E.X evolved from an earlier PyQt5 + polling file-IPC prototype (`GlaDOS`). Iterative increments allowed proven interaction concepts (two-stage decision making, OS automation, persistent chat context) to be re-architected cleanly onto FastAPI, Server-Sent Events (SSE), and PyWebView while deferring lower-priority parity items to tracked roadmap sprints.
4. **Early Risk Mitigation for Multimodal Concurrency:** Integrating asynchronous HTTP streaming, concurrent thread pools (`_tts_pool` and `TaskManager._pool`), live browser webcam capture, and barge-in voice interruption introduces race conditions and synchronization hazards. Incremental integration isolated and stabilized each streaming channel progressively.
5. **Clear Separation of Completed vs. Roadmap Deliverables:** An incremental backlog explicitly tracks verified completed modules versus in-progress roadmap capabilities (such as native Speech-to-Speech streaming and multi-variation image generation), preventing scope creep while preserving a submission-ready core release.

### Application of the Development Model to the Project

The development of D.E.X followed five distinct evolutionary increments mapped directly onto repository artifacts:

| Increment | Architectural Focus | Key Deliverables & Code Evidence | Verification Basis |
|---|---|---|---|
| **Increment 1: Core FastAPI + RAG Chat Foundation** | Single-user REST & CLI chat engine with FAISS memory | [app/main.py](file:///d:/PROJECTS/DEX/app/main.py), [app/models.py](file:///d:/PROJECTS/DEX/app/models.py), [app/services/groq_service.py](file:///d:/PROJECTS/DEX/app/services/groq_service.py), [app/services/realtime_service.py](file:///d:/PROJECTS/DEX/app/services/realtime_service.py), [app/services/vector_store.py](file:///d:/PROJECTS/DEX/app/services/vector_store.py), [test.py](file:///d:/PROJECTS/DEX/test.py) | CLI interaction via `test.py` and `/chat`, `/chat/realtime` endpoints |
| **Increment 2: Two-Stage Cognitive Brain & Task Automation** | Unified `/chat/dex/stream` SSE pipeline, intent routing, async tasks, and Win32 automation | [app/services/brain_service.py](file:///d:/PROJECTS/DEX/app/services/brain_service.py), [app/services/decision_types.py](file:///d:/PROJECTS/DEX/app/services/decision_types.py), [app/services/task_executor.py](file:///d:/PROJECTS/DEX/app/services/task_executor.py), [app/services/task_manager.py](file:///d:/PROJECTS/DEX/app/services/task_manager.py), [frontend/viewer.html](file:///d:/PROJECTS/DEX/frontend/viewer.html) | Multi-intent parsing, background task polling, and Win32 action dispatch |
| **Increment 3: Multimodal Vision & Local Neural Speech** | Live PIP camera vision analysis, Kokoro-ONNX 24 kHz TTS, parallel sentence buffering, and starter cues | [app/services/vision_service.py](file:///d:/PROJECTS/DEX/app/services/vision_service.py), [app/services/tts_service.py](file:///d:/PROJECTS/DEX/app/services/tts_service.py), [app/generate_thinking_audio.py](file:///d:/PROJECTS/DEX/app/generate_thinking_audio.py), `database/camera_captures/` | Executed TTS streaming and 11 captured camera frames in `database/camera_captures/` |
| **Increment 4: Local Edge Optimization (ONNX + GGUF Offline Mode)** | PyTorch-free ONNX BGE-small embeddings with MD5 cache and offline `llama-cpp-python` GGUF switching | [app/services/onnx_embed_service.py](file:///d:/PROJECTS/DEX/app/services/onnx_embed_service.py), [app/services/local_llm_service.py](file:///d:/PROJECTS/DEX/app/services/local_llm_service.py), `/api/mode` endpoints | Sub-10 ms vector query latency in `logs.txt` (`0.008s`) and mode switch API |
| **Increment 5: Glassmorphic WebGL UI & Native Desktop Shell** | Deep-cosmos glassmorphic UI, GLSL 3D Simplex noise orb, PyWebView launcher, and animated splash screen | [frontend/index.html](file:///d:/PROJECTS/DEX/frontend/index.html), [frontend/style.css](file:///d:/PROJECTS/DEX/frontend/style.css), [frontend/orb.js](file:///d:/PROJECTS/DEX/frontend/orb.js), [frontend/splash.html](file:///d:/PROJECTS/DEX/frontend/splash.html), [dex.py](file:///d:/PROJECTS/DEX/dex.py) | Full desktop/web request traces verified in `logs.txt` |

*Table 1.1: Evolution of Architectural Increments from GlaDOS Prototype to D.E.X*

| Unified Process Phase | Primary Engineering Activities in D.E.X | Corresponding Thesis Chapter |
|---|---|---|
| **Inception** | Defined problem statement, identified 11 subsystems, authored non-functional/functional SRS, established security/reliability bounds, estimated 184.68 DFP | Chapter 3 |
| **Elaboration** | Designed DI-based service classes, `RealtimeGroqService(GroqService)` and `OnnxEmbeddings(Embeddings)` inheritance, SSE EFD, class state machines, Level 0–2 DFDs, and hybrid storage schema | Chapter 4 |
| **Construction** | Implemented 32 source files (29 non-empty; `8,976` SLOC), configured `.env` and `config.py`, integrated Kokoro-ONNX, FAISS, Groq, Tavily, Pollinations.ai, and WebGL frontend | Chapter 5 |
| **Transition** | Executed Alpha unit test suite (20 test cases), analyzed live runtime trace (`logs.txt`), computed actual DSLOC (`8.976 KLOC`), and audited DFP vs. DSLOC cost variance (`-2.93%`) | Chapter 6 |

*Table 1.2: Mapping of Unified Process Phases to D.E.X Project Milestones*

### Software Development Lifecycle Diagram

```mermaid
flowchart LR
    P0["Legacy Prototype Analysis\n(GlaDOS PyQt5 + File IPC)"] --> INC

    subgraph INC["Phase 1: Inception"]
        I1["Problem Definition"] --> I2["SRS & Subsystem Scope"]
        I2 --> I3["DFP Size & Cost Estimation"]
    end

    INC --> ELAB

    subgraph ELAB["Phase 2: Elaboration"]
        E1["Object & Inheritance Model"] --> E2["Dynamic Sequence, EFD & State"]
        E2 --> E3["Level 0-2 DFD & Hybrid DB Design"]
    end

    ELAB --> CONST

    subgraph CONST["Phase 3: Construction (Iterative Increments)"]
        direction TB
        C1["Inc 1: FastAPI + Groq + FAISS RAG"] --> C2["Inc 2: Two-Stage Brain + Task Queue"]
        C2 --> C3["Inc 3: Vision + Kokoro-ONNX TTS"]
        C3 --> C4["Inc 4: ONNX Embeddings + Local GGUF"]
        C4 --> C5["Inc 5: Glassmorphic WebGL UI + PyWebView"]
        C5 -. "Profiling & Refactor Feedback" .-> C1
    end

    CONST --> TRANS

    subgraph TRANS["Phase 4: Transition"]
        T1["Alpha Unit & Runtime Log Testing"] --> T2["DSLOC & COCOMO Audit"]
        T2 --> T3["DFP vs. DSLOC Variance Analysis"]
        T3 --> T4["Desktop & Server Release\n(dex.py / run.py)"]
    end
```

*Figure 1.1: Iterative and Incremental Unified Process SDLC Model Applied to D.E.X*

---

## Chapter 2: Project's Process Documentation

### 2.1 Introduction

#### Project Background and Overview

Personal conversational assistants have transitioned from rigid rule-matched command parsers into reasoning-capable multimodal interfaces powered by Large Language Models (LLMs), dense vector retrieval, and neural speech synthesis. Despite rapid progress in foundation models, most consumer-facing assistants remain fragmented across disconnected interfaces: browser-only chat portals cannot invoke local desktop applications or manipulate workstation audio; local model runners lack live web retrieval and structured intent routing; and cloud speech synthesis introduces perceptible network round-trip latency during interactive dialogue.

**D.E.X (Digital Entity eXperience)** is a unified, single-user personal AI assistant engineered to consolidate conversational reasoning, real-time internet search, personalized long-term vector memory, live camera vision, neural text-to-speech, and Windows operating system automation inside a single cohesive runtime. Its system architecture spans four logical layers—Presentation (`frontend/` and `dex.py`), API Gateway (`app/main.py`), Cognitive & Execution Services (`app/services/`), and Local Storage & External Providers (`database/`, `models/`, and cloud APIs)—as illustrated in Figure 2.1.

```mermaid
flowchart TB
    subgraph Client["Presentation & Desktop Shell Layer"]
        PYW["PyWebView Desktop Shell\n(dex.py + splash.html)"]
        WEB["Glassmorphic Web UI\n(index.html, style.css, script.js)"]
        ORB["WebGL 3D Simplex Noise Orb\n(orb.js)"]
        VIEW["Async Result Viewer\n(viewer.html)"]
        MEDIA["Browser Web Speech API & MediaDevices Camera"]
    end

    subgraph Gateway["API Gateway & Middleware Layer (FastAPI / Uvicorn)"]
        MID["CORS & TimingMiddleware\n(app/main.py)"]
        ROUTES["REST & SSE Endpoints\n(/chat/dex/stream, /api/mode, /tasks, /tts, /health)"]
        STREAM["_stream_generator + Parallel TTS Pool\n(Sentence Buffering & Base64 Audio)"]
    end

    subgraph Services["Core Cognitive & Execution Services (app/services/)"]
        CHAT["ChatService\n(Session & Mode Orchestrator)"]
        BRAIN["BrainService\n(Two-Stage Classifier & Payload Extractor)"]
        GROQ["GroqService\n(Cloud LLM + Multi-Key Failover)"]
        RT["RealtimeGroqService\n(Query Extraction + Tavily RAG)"]
        LOCAL["LocalLlmService\n(Offline GGUF via llama-cpp-python)"]
        VIS["VisionService\n(Multimodal Frame Analyzer)"]
        EXEC["TaskExecutor & TaskManager\n(OS Actions, Pollinations, Content Pool)"]
        TTS["TTS_Service\n(Pre-warmed Kokoro-ONNX 24 kHz)"]
        VEC["VectorStoreService + OnnxEmbeddings\n(FAISS + BGE-small-en-v1.5 ONNX)"]
    end

    subgraph DataExt["Local Persistence & External Providers"]
        DISK["Disk Stores\n(learning_data/*.txt, chats_data/*.json,\nvector_store/*, camera_captures/*)"]
        MODELS["Local Neural Weights\n(models/kokoro/, models/embed-model/, models/llm/)"]
        EXT["External Cloud & OS Interfaces\n(Groq API, Tavily API, Pollinations.ai, Win32 ctypes)"]
    end

    PYW --> WEB
    WEB --> ORB
    WEB --> MEDIA
    WEB -->|HTTP / SSE Fetch| MID
    VIEW -->|GET /tasks/id| MID
    MID --> ROUTES --> STREAM
    ROUTES --> CHAT
    CHAT --> BRAIN
    CHAT --> GROQ
    CHAT --> RT
    CHAT --> LOCAL
    CHAT --> VIS
    CHAT --> EXEC
    STREAM --> TTS
    GROQ --> VEC
    RT --> VEC
    LOCAL --> VEC
    VEC --> DISK
    VEC --> MODELS
    TTS --> MODELS
    LOCAL --> MODELS
    GROQ --> EXT
    RT --> EXT
    VIS --> EXT
    EXEC --> EXT
    CHAT --> DISK
```

*Figure 2.1: High-Level Layered System Architecture of D.E.X*

#### Motivation and Significance

The engineering motivation for D.E.X arises directly from four practical limitations observed during the evolution of its predecessor prototype (`GlaDOS`, documented in [changes.txt](file:///d:/PROJECTS/DEX/changes.txt)):

1. **Eliminating File-Polling IPC and Selenium Overhead:** The earlier `GlaDOS` architecture relied on a PyQt5 desktop GUI communicating through 5 ms filesystem `.data` polling and headless Selenium Chrome scraping for speech input. Replacing file-based IPC with FastAPI asynchronous endpoints and Server-Sent Events (SSE) eliminates polling overhead while enabling token-by-token streaming and live activity telemetry.
2. **Overcoming Cloud-Only Dependency and Rate Limits:** Purely cloud-backed assistants fail entirely during network outages and suffer abrupt service disruptions under daily token quotas. D.E.X addresses this through two complementary mechanisms: round-robin/fallback multi-key Groq rotation across configured keys (`GROQ_API_KEY`, `GROQ_API_KEY_2`, `GROQ_API_KEY_3`) and a dedicated offline GGUF inference engine (`LocalLlmService`) toggleable at runtime.
3. **Eliminating PyTorch Cold-Start and Cloud TTS Latency:** Loading full PyTorch and `sentence-transformers` stacks at startup consumes hundreds of megabytes of RAM and multiple seconds of initialization latency, while cloud TTS services like `edge-tts` add network latency before speech begins. By migrating to `onnxruntime` + Rust `tokenizers` for `BAAI/bge-small-en-v1.5` embeddings and pre-warmed `kokoro-onnx` neural TTS, D.E.X achieves sub-10 ms vector retrieval (`0.008 s` observed in `logs.txt`) and fully offline speech generation.
4. **Unifying Conversational AI with OS and Multimodal Control:** Modern productivity demands seamless transitions between answering questions, searching live web events, inspecting physical objects via webcam, launching local applications, and delegating heavy generation tasks asynchronously without blocking the conversational thread.

The project is significant as a reproducible blueprint for **privacy-capable, low-footprint hybrid desktop AI engineering**, demonstrating how modern quantized open-weight models, ONNX runtime acceleration, and asynchronous web protocols can coexist inside a single-user local workstation application.

#### Literature Review and Research Gap

The design of D.E.X draws upon established academic advances in retrieval-augmented generation, dense vector indexing, neural text-to-speech, quantized local LLM inference, and procedural graphics:

1. **Retrieval-Augmented Generation (RAG):** Lewis et al. [1] introduced the RAG paradigm, coupling non-parametric dense retrieval over external document corpora with parametric sequence-to-sequence generation to mitigate factual hallucination and enable dynamic knowledge updates without retraining model weights. D.E.X applies this formulation to personal user memory (`database/learning_data/*.txt`) and past chat transcripts (`database/chats_data/*.json`).
2. **Dense Similarity Search and Compact Text Embeddings:** Johnson, Douze, and Jégou [2] established FAISS (Facebook AI Similarity Search) as a high-throughput indexing and $k$-nearest-neighbor selection engine for dense vector spaces. Complementing indexing efficiency, Xiao et al. [3] introduced the BAAI General Embedding (BGE) family (`C-Pack`), utilizing contrastive learning with hard negatives to achieve strong retrieval accuracy in compact architectures such as `bge-small-en-v1.5` (384 dimensions). D.E.X pairs FAISS with an ONNX-compiled `bge-small-en-v1.5` runtime (`OnnxEmbeddings`) to eliminate heavy PyTorch runtime overhead on consumer CPUs.
3. **Open-Weight Foundation Models and Local Quantization:** Touvron et al. [4] demonstrated with LLaMA that compact, open-weight transformer architectures trained on curated public corpora can rival proprietary systems, while Yang et al. [5] extended dense and Mixture-of-Experts open architectures across multilingual reasoning and coding in the Qwen2 technical report. Paired with integer quantization formats (GGUF via `llama.cpp`), these advances allow 4B-class instruction models to execute locally within consumer RAM/VRAM budgets alongside cloud-hosted 20B–120B Groq endpoints.
4. **Expressive Neural Speech Synthesis:** Li et al. [6] demonstrated in StyleTTS 2 that style diffusion and adversarial training against large speech language models yield human-level prosody without requiring speaker reference clips. Modern compact derivative architectures packaged via `kokoro-onnx` [11] compress high-fidelity 24 kHz synthesis into an ~310 MB ONNX graph suitable for real-time local CPU synthesis.
5. **Procedural WebGL Interfaces:** Perlin's Simplex noise algorithm, formally analyzed and simplified for shader implementation by Gustavson [7], reduces high-dimensional noise evaluation complexity from $O(n 2^n)$ to $O(n^2)$ while removing axis-aligned grid artifacts, enabling smooth real-time 60 FPS GPU-accelerated UI feedback (`OrbRenderer`).

| Domain / Reference | Existing Capability in Literature & Tools | Identified Research / Engineering Gap | How D.E.X Addresses the Gap |
|---|---|---|---|
| **Conversational RAG** [1], [2], [3] | High-accuracy semantic retrieval via FAISS + Transformer embeddings, typically coupled to heavy PyTorch stacks or cloud vector DBs | PyTorch initialization bloat and external DB latency on single-user local desktops | Custom `OnnxEmbeddings` (`onnxruntime` + Rust `tokenizers`) + MD5-cached local FAISS store (`0.008 s` retrieval) |
| **Hybrid LLM Execution** [4], [5] | Cloud APIs offer 70B–120B throughput; local GGUF runners offer privacy/offline resilience | Most assistants force a binary choice between cloud-only or offline-only operation | Runtime `/api/mode` toggle between multi-key Groq cloud models and local `llama-cpp-python` GGUF engine |
| **Neural TTS Streaming** [6], [11] | High-naturalness local TTS models (`kokoro-onnx`) exist as standalone batch scripts | Sequential generation of full multi-paragraph replies creates multi-second verbal silence | Sentence-buffered parallel `_tts_pool` inside SSE `_stream_generator` + pre-generated starter audio cues |
| **Multimodal Routing & OS Control** | Standalone tool-calling agents or brittle regex chatbots | Single-stage prompts conflate questions with OS tasks and waste latency on full-context classification | Two-stage `BrainService` (`20B` fast classifier + structured few-shot extractor) separating instant vs. async background tasks |

*Table 2.1: Comparative Summary of Literature Review and Research Gaps*

#### Project Objectives

The primary engineering objectives established for D.E.X are:

1. **To design and implement a hybrid online–offline execution architecture** supporting seamless switching between Groq-hosted cloud LLMs and local quantized GGUF models (`llama-cpp-python`) without losing conversational history or RAG memory.
2. **To build a two-stage cognitive intent classifier and task router (`BrainService`)** capable of distinguishing `general`, `realtime`, `camera`, `task`, and `mixed` requests, resolving conversational corrections from recent turns, and dispatching instant OS actions in parallel with asynchronous heavy jobs.
3. **To engineer a lightweight, zero-PyTorch-dependency local RAG memory subsystem** using ONNX Runtime (`BAAI/bge-small-en-v1.5`) and MD5-validated FAISS disk caching to inject personal learning context and past chat history within bounded prompt lengths.
4. **To deliver low-latency local neural voice synthesis** via pre-warmed `kokoro-onnx` (24 kHz WAV), sentence-level concurrent synthesis during SSE text streaming, pre-loaded starter audio cues, and client-side voice barge-in interruption.
5. **To provide multimodal webcam vision and Windows OS automation** through live PIP browser frame capture, vision-LLM scene/OCR analysis, Win32 system/media controls, desktop app launching, and a standalone `pywebview` desktop launcher with animated WebGL 3D orb feedback.

#### Expected Outcome of the Project

Upon completion of the four Unified Process phases, the expected deliverables of D.E.X are:

1. A modular, production-structured FastAPI backend (`app/`) and zero-build WebGL/glassmorphic frontend (`frontend/`) deployable either as a local web server (`python run.py`) or as a standalone Windows desktop application (`python dex.py`).
2. Verified end-to-end support for five unified interaction workflows: general RAG conversation, Tavily-grounded realtime search, live camera vision analysis, instant OS/web task automation, and asynchronous background content/image generation via `/tasks/{task_id}` and `viewer.html`.
3. Empirical validation of latency, reliability, software sizing (`DFP` and `DSLOC`), and Alpha test compliance documented in a rigorous engineering thesis.

---

## Chapter 3: Inception Phase

### 3.1 Initial Description of Problem

Modern personal computing workflows frequently force users to context-switch across isolated tools: a browser tab for conversational AI, a search engine for live facts, native desktop menus for launching applications or adjusting media playback, and separate creative interfaces for writing drafts or generating images. Furthermore, existing virtual assistants suffer from four core engineering bottlenecks identified during the pre-project problem analysis and the transition from the `GlaDOS` prototype (`changes.txt`):

1. **Latency and Coupling in Legacy IPC Pipelines:** File-polling mechanisms (such as 5 ms `.data` file polling in `GlaDOS`) waste CPU cycles, complicate error handling, and prevent progressive token streaming and inline speech playback.
2. **Cloud-Only Vulnerability and Quota Exhaustion:** Assistants tied exclusively to single cloud API keys fail completely when rate limits (HTTP 429) or internet outages occur, leaving users without conversational continuity or local fallback.
3. **Startup and Synthesis Overhead in Local AI Pipelines:** Importing full PyTorch and `sentence-transformers` libraries for local Retrieval-Augmented Generation (RAG) imposes heavy RAM usage and slow cold-start times, while cloud Text-to-Speech engines introduce network stalls before audio begins playing.
4. **Lack of Unified Multimodal Intent Routing:** Without a dedicated cognitive triage layer, conversational queries, real-time web searches, webcam visual inspection requests, and multi-action OS automation commands either fail to execute or incur unnecessary web searches and tool latencies.

**Problem Statement:**  
*To design and engineer a single-user, hybrid online–offline multimodal AI assistant (D.E.X) for Windows systems that unifies natural conversation, personal FAISS vector memory via lightweight ONNX embeddings, real-time Tavily web grounding, live camera vision, pre-warmed local Kokoro-ONNX neural speech synthesis, and Windows OS/media automation under a streaming FastAPI architecture and a responsive glassmorphic WebGL desktop/web interface.*

---

### 3.2 Software Requirement Specification (SRS)

#### 3.2.1 Non-Functional Requirements

##### Hardware Requirements

The hardware requirements depend on whether D.E.X operates purely in **Online Mode** (offloading primary LLM and vision inference to Groq cloud endpoints while running embeddings and Kokoro-ONNX TTS locally) or activates **Offline Mode** (running quantized GGUF models locally via `llama-cpp-python`).

| Component | Minimum Requirement (Online + Local TTS/RAG) | Recommended Requirement (Full Hybrid + Local GGUF LLM) |
|---|---|---|
| **Processor (CPU)** | 64-bit x86_64 multi-core CPU (e.g., 4 cores, 2.0 GHz+); AVX2 support for ONNX Runtime | 64-bit 6+ core CPU (reference dev host observed: AMD64 Family 25 Model 33 Stepping 2) |
| **System Memory (RAM)** | 8 GB RAM (~50 MB ONNX embeddings + ~350 MB Kokoro-ONNX + OS/WebView overhead) | 16 GB+ RAM (required to hold quantized 4B GGUF weights with `n_ctx=4096`) |
| **Graphics / GPU** | Integrated GPU supporting WebGL 1.0 (for `OrbRenderer` GLSL shaders) | Dedicated GPU (NVIDIA CUDA / Vulkan-capable, 6–8 GB+ VRAM recommended for `LOCAL_LLM_N_GPU_LAYERS=-1`) `[VERIFICATION REQUIRED]` |
| **Storage Space** | 2 GB free SSD space (for code, dependencies, ~133 MB `model.onnx`, ~325 MB `kokoro.onnx`, `voices.bin`, and FAISS cache) | 10 GB+ free SSD space (to accommodate multiple `.gguf` LLM files in `models/llm/`) |
| **Audio & Video Peripherals** | Audio output device (speakers/headphones); Microphone for Web Speech STT | HD Webcam (640x480+ via `getUserMedia`) + Noise-canceling microphone for voice interruption |

*Table 3.1: Minimum and Recommended Hardware Requirements*

##### Software Requirements

| Layer | Software / Library | Version / Observed Specification | Role in D.E.X |
|---|---|---|---|
| **Operating System** | Microsoft Windows 10 / Windows 11 (64-bit) | Observed: `Windows-11-10.0.26200-SP0` | Native host OS; required for Win32 `ctypes.windll.user32`/`shell32` automation and `os.startfile` |
| **Python Runtime** | CPython 3.10+ | Observed runtime in `logs.txt`: Python 3.12 (`pythoncore-3.12-64`); sandbox check: Python 3.15.2 | Backend interpreter and process supervisor |
| **Web Framework & Server** | `fastapi`, `uvicorn[standard]`, `pydantic`, `python-dotenv`, `requests`, `httpx` | Declared in `requirements.txt` (`httpx` used for Pollinations image download) | Asynchronous ASGI server, request validation, SSE streaming, HTTP clients |
| **Desktop Shell** | `pywebview` (Edge WebView2 backend on Windows) | Declared in `requirements.txt` | Native desktop window (`dex.py`), splash screen host, JS evaluation bridge |
| **Cloud AI & Search SDKs** | `groq`, `langchain`, `langchain-core`, `langchain-community`, `langchain-groq`, `tavily-python`, `cohere` | Declared in `requirements.txt` | Groq LLM clients, prompt templates, Tavily search integration |
| **Local LLM Engine** | `llama-cpp-python` | Declared in `requirements.txt` | Offline `.gguf` inference with configurable GPU layer offloading |
| **Local Neural TTS** | `kokoro`, `kokoro-tts`, `kokoro-onnx`, `soundfile` | Declared in `requirements.txt` | Local 24 kHz WAV speech synthesis (`models/kokoro/kokoro.onnx` + `voices.bin`) |
| **Vector Search & Embeddings** | `onnxruntime`, `tokenizers`, `faiss-cpu`, `numpy`, `langchain-huggingface`, `langchain-text-splitters`, `sentence-transformers`, `transformers`, `torch` | Declared in `requirements.txt` | Primary ONNX BGE-small embedding pipeline, FAISS vector index, PyTorch fallback |
| **Media & Utilities** | `Pillow` (`PIL.ImageGrab` used at runtime), `rich` | `PIL` imported lazily in `task_executor.py`; `rich` in `requirements.txt` | Desktop screenshot capture (`_do_system_control`) |
| **Client Browser Engine** | Chromium / Google Chrome / Microsoft Edge WebView2 | WebGL 1.0, Web Speech API (`webkitSpeechRecognition`), `MediaDevices`, `ReadableStream` | Executes zero-build HTML5/CSS3/JS/GLSL frontend |

*Table 3.2: Software Stack, Runtime Engines, and Package Dependencies*

##### Communication Interfaces

D.E.X exposes local HTTP/REST and Server-Sent Events (SSE) endpoints on `0.0.0.0:8000` (accessed via `http://127.0.0.1:8000` or `http://localhost:8000`), communicates externally over HTTPS with cloud AI APIs, and interfaces locally with Windows OS subsystems:

| Interface / Endpoint | Method / Protocol | Payload / Format | Purpose |
|---|---|---|---|
| `GET /` | HTTP 302 Redirect | Redirect to `/app/` | Routes browser root directly to glassmorphic web UI |
| `GET /app/` | HTTP Static Mount | HTML5, CSS3, ES6 JS, GLSL, MP3, ICO/PNG | Serves `frontend/` assets via FastAPI `StaticFiles` |
| `GET /api` | HTTP GET / JSON | JSON endpoint directory | Lists available backend routes |
| `GET /health` | HTTP GET / JSON | Service readiness flags | Used by `dex.py` splash poller and `script.js` status dot |
| `GET /api/mode`, `POST /api/mode` | HTTP GET/POST / JSON | `ModeUpdateRequest` / `ModeResponse` | Reads or switches execution mode (`online` / `offline`) |
| `POST /chat/dex/stream` | HTTP POST / SSE | `ChatRequest` -> `text/event-stream` | Primary unified route: 2-stage brain routing, tasks, vision, RAG, inline TTS |
| `POST /chat`, `POST /chat/stream` | HTTP POST / JSON or SSE | `ChatRequest` -> `ChatResponse` or SSE | Direct general-mode conversational routes |
| `POST /chat/realtime`, `POST /chat/realtime/stream` | HTTP POST / JSON or SSE | `ChatRequest` -> `ChatResponse` or SSE | Direct Tavily-augmented realtime conversational routes |
| `GET /chat/history/{session_id}` | HTTP GET / JSON | Chronological `ChatMessage` array | Retrieves full conversation history for a session |
| `GET /tasks/{task_id}`, `GET /tasks/{task_id}/image` | HTTP GET / JSON or PNG | `TaskEntry` status or `image/png` bytes | Polls background job state and serves generated images |
| `POST /tts` | HTTP POST / Binary WAV | `{"text": "..."}` -> `audio/wav` | On-demand Kokoro-ONNX speech synthesis |
| Groq Cloud API | Outbound HTTPS / JSON & SSE | `api.groq.com/openai/v1/chat/completions` | Primary, Brain, Vision, and Query-Extraction inference |
| Tavily Search API | Outbound HTTPS / JSON | `TavilyClient.search(...)` | Live web search results and AI-synthesized answer |
| Pollinations.ai Image API | Outbound HTTPS / PNG | `https://image.pollinations.ai/prompt/...` | Flux `1024x1024` image generation via `httpx.Client` |
| Windows Win32 OS Interface | Native IPC / `ctypes` / `subprocess` | `user32.dll`, `shell32.dll`, `os.startfile` | Taskbar AppUserModelID, workstation lock, media keys, app launch |

*Table 3.3: HTTP, SSE, and OS Communication Interfaces*

---

#### 3.2.2 Functional Requirements

##### Identification of All Project Subsystems

Based on the modular architecture in `d:\PROJECTS\DEX`, the system comprises **11 distinct software subsystems** mapped directly to actual implementation files:

| Subsystem ID | Subsystem Name | Corresponding Implementation Files |
|---|---|---|
| **Subsystem 1** | Desktop Launcher & Lifecycle Management Subsystem | [dex.py](file:///d:/PROJECTS/DEX/dex.py), [run.py](file:///d:/PROJECTS/DEX/run.py), [frontend/splash.html](file:///d:/PROJECTS/DEX/frontend/splash.html) |
| **Subsystem 2** | API Gateway, Middleware & SSE Streaming Subsystem | [app/main.py](file:///d:/PROJECTS/DEX/app/main.py), [app/models.py](file:///d:/PROJECTS/DEX/app/models.py), [config.py](file:///d:/PROJECTS/DEX/config.py), [app/utils/logger.py](file:///d:/PROJECTS/DEX/app/utils/logger.py) |
| **Subsystem 3** | Conversation Orchestration & Session Persistence Subsystem | [app/services/chat_service.py](file:///d:/PROJECTS/DEX/app/services/chat_service.py) |
| **Subsystem 4** | Two-Stage Cognitive Brain & Intent Routing Subsystem | [app/services/brain_service.py](file:///d:/PROJECTS/DEX/app/services/brain_service.py), [app/services/decision_types.py](file:///d:/PROJECTS/DEX/app/services/decision_types.py) |
| **Subsystem 5** | Cloud LLM, Key Rotation & Realtime Web Search Subsystem | [app/services/groq_service.py](file:///d:/PROJECTS/DEX/app/services/groq_service.py), [app/services/realtime_service.py](file:///d:/PROJECTS/DEX/app/services/realtime_service.py), [app/utils/key_rotation.py](file:///d:/PROJECTS/DEX/app/utils/key_rotation.py), [app/utils/retry.py](file:///d:/PROJECTS/DEX/app/utils/retry.py), [app/utils/time_info.py](file:///d:/PROJECTS/DEX/app/utils/time_info.py) |
| **Subsystem 6** | Local Offline LLM Inference Subsystem | [app/services/local_llm_service.py](file:///d:/PROJECTS/DEX/app/services/local_llm_service.py) |
| **Subsystem 7** | Personal Vector Memory (RAG) & ONNX Embedding Subsystem | [app/services/vector_store.py](file:///d:/PROJECTS/DEX/app/services/vector_store.py), [app/services/onnx_embed_service.py](file:///d:/PROJECTS/DEX/app/services/onnx_embed_service.py) |
| **Subsystem 8** | Local Neural Text-to-Speech (Kokoro-ONNX) Subsystem | [app/services/tts_service.py](file:///d:/PROJECTS/DEX/app/services/tts_service.py), [app/generate_thinking_audio.py](file:///d:/PROJECTS/DEX/app/generate_thinking_audio.py) |
| **Subsystem 9** | Multimodal Vision & Camera Analysis Subsystem | [app/services/vision_service.py](file:///d:/PROJECTS/DEX/app/services/vision_service.py) |
| **Subsystem 10** | OS Task Execution & Background Job Queue Subsystem | [app/services/task_executor.py](file:///d:/PROJECTS/DEX/app/services/task_executor.py), [app/services/task_manager.py](file:///d:/PROJECTS/DEX/app/services/task_manager.py) |
| **Subsystem 11** | Glassmorphic Web Client, WebGL 3D Orb & Result Viewer Subsystem | [frontend/index.html](file:///d:/PROJECTS/DEX/frontend/index.html), [frontend/script.js](file:///d:/PROJECTS/DEX/frontend/script.js), [frontend/orb.js](file:///d:/PROJECTS/DEX/frontend/orb.js), [frontend/style.css](file:///d:/PROJECTS/DEX/frontend/style.css), [frontend/viewer.html](file:///d:/PROJECTS/DEX/frontend/viewer.html), [test.py](file:///d:/PROJECTS/DEX/test.py) |

*Table 3.4: Identification of D.E.X Subsystems and Source Modules*

##### Functional Requirements of Subsystem 1: Desktop Launcher & Lifecycle Management Subsystem
- **FR-1.1:** Launch the FastAPI/Uvicorn backend process (`run.py`) automatically as a child subprocess upon desktop startup (`dex.py`), setting Windows `AppUserModelID` (`dex.assistant.desktop`) and locating or dynamically synthesizing a Windows `.ico` icon from `.png` assets.
- **FR-1.2:** Display a `520x380` animated splash window (`splash.html`) featuring a WebGL 3D orb while polling `GET /health` every `0.2 s` up to `MAX_STARTUP_TIMEOUT = 60.0 s`, updating asymptotic progress and stage labels (`Starting local server...`, `Loading vector store & memory...`, etc.).
- **FR-1.3:** Validate environment configuration (`GROQ_API_KEY`, `CHATS_DATA_DIR`, `LEARNING_DATA_DIR`), initialize `TeeStream` file logging to `logs.txt`, and generate missing starter audio cues via `app.generate_thinking_audio` before starting Uvicorn (`run.py`).
- **FR-1.4:** Transition smoothly upon health readiness (`startExitAnimation()`, resize to `1280x800`, navigate to `http://127.0.0.1:8000`) and terminate the entire server process tree (`taskkill /F /T /PID`) on window close.

##### Functional Requirements of Subsystem 2: API Gateway, Middleware & SSE Streaming Subsystem
- **FR-2.1:** Initialize all core singleton services in strict dependency order inside FastAPI's `lifespan` context manager and persist active chat sessions plus shut down thread pools (`_tts_pool`, `task_manager`) gracefully upon shutdown.
- **FR-2.2:** Validate incoming HTTP payloads via Pydantic schemas (`ChatRequest` enforcing `1 <= len(message) <= 32,000`, `TTSRequest` enforcing `1 <= len(text) <= 5,000`, `ModeUpdateRequest`).
- **FR-2.3:** Intercept all HTTP requests via `TimingMiddleware` to record method, path, HTTP status code, and wall-clock latency in seconds.
- **FR-2.4:** Format heterogeneous service yields (`str` text chunks, `_activity`, `_search_results`, `_actions`, `_background_tasks`) into `text/event-stream` SSE frames, while performing sentence-boundary buffering and concurrent `_tts_pool` audio synthesis when `tts=True`.

##### Functional Requirements of Subsystem 3: Conversation Orchestration & Session Persistence Subsystem
- **FR-3.1:** Manage per-session chronological message lists (`Dict[str, List[ChatMessage]]`), generating UUID4 session IDs when omitted and validating caller-supplied session IDs against path-traversal and length bounds.
- **FR-3.2:** Load existing session JSON files lazily from `database/chats_data/chat_<safe_id>.json` into memory and flush active sessions atomically under a `threading.Lock` every 5 streamed chunks and on turn completion.
- **FR-3.3:** Format conversation history into `(user, assistant)` tuple pairs capped at `MAX_CHAT_HISTORY_TURNS = 10` for bounded prompt context injection.
- **FR-3.4:** Manage the runtime execution mode (`active_mode`: `"online"` or `"offline"`), guarding offline transitions against unloaded local GGUF models, and orchestrate routing across all five cognitive categories in `process_dex_message_stream()`.

##### Functional Requirements of Subsystem 4: Two-Stage Cognitive Brain & Intent Routing Subsystem
- **FR-4.1:** In **Stage 1 (`classify_primary`)**, classify each user message along with up to `MAX_CONTEXT_TURNS = 6` turns of recent history into exactly one category: `general`, `realtime`, `camera`, `task`, or `mixed`, stripping `<think>...</think>` reasoning tokens if emitted by the model.
- **FR-4.2:** Detect conversational corrections and follow-ups (e.g., `"no I said"`, `"i meant"`, `"the other"`, `"do that again"`) so follow-up utterances inherit the original category or target domain.
- **FR-4.3:** In **Stage 2 (`classify_task` & `extract_task_payloads`)**, decompose `task` and `mixed` requests using 18 few-shot examples into structured `(task_type, clean_query)` tuples across `open`, `launch_app`, `system_control`, `media_control`, `play`, `generate_image`, `content`, `google_search`, `youtube_search`, `open_webcam`, and `close_webcam`.
- **FR-4.4:** Provide deterministic rule-based fast paths (e.g., `rule-fast` for webcam toggles) and full rule-based fallback classification (`_rule_based_primary`, `_rule_based_task`, regex payload extractors) whenever Groq brain LLMs are unavailable or offline.

##### Functional Requirements of Subsystem 5: Cloud LLM, Key Rotation & Realtime Web Search Subsystem
- **FR-5.1:** Load all configured Groq API keys (`GROQ_API_KEY`, `GROQ_API_KEY_2`, `GROQ_API_KEY_3`, ...) and separate Brain vs. Chat starting key indices (`get_next_key_pair`) to distribute load and automatically fall back across keys upon HTTP 429 or transient failures.
- **FR-5.2:** Assemble layered system prompts combining `DEX_SYSTEM_PROMPT`, live timestamp (`get_time_information()`), retrieved FAISS context (escaped via `escape_curly_braces`), optional search results, and mode addenda (`GENERAL_CHAT_ADDENDUM` / `REALTIME_CHAT_ADDENDUM`).
- **FR-5.3:** Detect and halt degenerate LLM repetition loops (`_detect_repetition_loop`, `_truncate_at_repetition`) during both blocking and streaming responses.
- **FR-5.4:** In `RealtimeGroqService`, optimize conversational questions into focused $\le 10$-word web queries (`_extract_search_query` using last 3 turns), query Tavily (`search_depth="fast"`, `include_answer=True`), emit structured `_search_results` widgets to the frontend, and ground LLM synthesis in retrieved search snippets.

##### Functional Requirements of Subsystem 6: Local Offline LLM Inference Subsystem
- **FR-6.1:** Locate a user-specified (`LOCAL_LLM_MODEL_PATH`) or auto-discovered `.gguf` file inside `models/llm/` at startup and load it into `llama_cpp.Llama` with configurable `n_gpu_layers` and `n_ctx`.
- **FR-6.2:** Report model availability (`is_available()`) to `/api/mode` and `ChatService.set_mode()`.
- **FR-6.3:** Execute blocking (`get_response`) and token-streaming (`stream_response`) completions offline while retrieving top-$k=3$ personal RAG context chunks from `VectorStoreService`.

##### Functional Requirements of Subsystem 7: Personal Vector Memory (RAG) & ONNX Embedding Subsystem
- **FR-7.1:** Prefer local ONNX Runtime inference (`OnnxEmbeddings`) over `models/embed-model/model.onnx` and `tokenizer.json` (applying mean-pooling over `attention_mask` and L2 normalization), automatically falling back to `HuggingFaceEmbeddings` when ONNX weights are absent.
- **FR-7.2:** Compute an MD5 signature (`_compute_data_signature`) over filenames, modification timestamps, and byte sizes across `database/learning_data/*.txt` and `database/chats_data/*.json`; load cached `index.faiss` immediately on signature match or rebuild and persist the index on change.
- **FR-7.3:** Split documents via `RecursiveCharacterTextSplitter` (`chunk_size=1000`, `chunk_overlap=200`) and expose cached FAISS retrievers (`get_retriever(k=10)` and `similarity_search(k=3)`).

##### Functional Requirements of Subsystem 8: Local Neural Text-to-Speech (Kokoro-ONNX) Subsystem
- **FR-8.1:** Initialize `Kokoro` using `models/kokoro/kokoro.onnx` and `voices.bin` and execute a startup `"warmup"` synthesis to compile the ONNX graph and load the phonemizer prior to receiving user requests.
- **FR-8.2:** Synthesize arbitrary text into in-memory 24,000 Hz WAV byte streams (`synthesize`) or files (`generate`) using configurable voice presets (`af_bella`) and speed multiplier (`TTS_SPEED`).
- **FR-8.3:** Pre-generate 10 short thinking cues (`starter_1.mp3`–`starter_10.mp3` in `frontend/audio/`) via `app/generate_thinking_audio.py` for zero-latency client playback during processing.

##### Functional Requirements of Subsystem 9: Multimodal Vision & Camera Analysis Subsystem
- **FR-9.1:** Validate base64-encoded images (`validate=True`), reject payloads exceeding `VISION_MAX_IMAGE_BYTES` (`5,000,000` bytes), detect MIME type (`image/jpeg`, `image/png`, `image/webp`) from magic bytes, and persist received frames to `database/camera_captures/`.
- **FR-9.2:** Send multimodal messages (`VISION_SYSTEM_PROMPT` + text query + `image_url`) to `GROQ_VISION_MODEL` across rotating Groq API clients (`_call_groq`), stripping `<think>` tags and handling content-policy rejections gracefully.
- **FR-9.3:** Support two capture flows: explicit/Live-mode attached image (`CAMERA_BYPASS_TOKEN`) and implicit camera query (`"What am I holding?"`), which instructs the frontend via `actions.cam.action = "open_and_capture"` to activate the webcam, capture a frame, and re-submit automatically.

##### Functional Requirements of Subsystem 10: OS Task Execution & Background Job Queue Subsystem
- **FR-10.1:** Partition classified intents into `INSTANT_INTENTS` (executed concurrently via a 6-worker `ThreadPoolExecutor` with `30 s` timeout) and `HEAVY_INTENTS` (`generate image`, `content`) dispatched asynchronously to `TaskManager`.
- **FR-10.2:** Execute instant desktop and web actions: launch local Windows apps (`APP_MAP` via `os.startfile`/`subprocess`), validate and open web URLs, construct Google/YouTube search and play URLs, lock workstation (`LockWorkStation`), capture full-screen PNG screenshots (`ImageGrab.grab`), and simulate Win32 media virtual keys (`0xAD`–`0xB1`, `0xCD`).
- **FR-10.3:** Manage background tasks in `TaskManager` (`max_workers=4`), tracking `TaskEntry` status (`running`, `completed`, `failed`), caching generated Pollinations Flux (`1024x1024`) image bytes in memory for `/tasks/{task_id}/image`, storing generated text for `viewer.html`, and purging entries older than `TASK_TTL = 3600 s`.

##### Functional Requirements of Subsystem 11: Glassmorphic Web Client, WebGL 3D Orb & Result Viewer Subsystem
- **FR-11.1:** Render a responsive dark glassmorphic interface (`#050510` background, `backdrop-filter: blur(32px)`) featuring a real-time WebGL 3D GLSL Simplex-noise orb (`OrbRenderer`) that pulses and rotates during streaming and TTS playback.
- **FR-11.2:** Stream SSE responses into chat bubbles with live typing cursor, stop-generation abort control, Activity Flow sidebar (`15` event step types), Live Search inspector widget, and Settings modal persisted in `localStorage`.
- **FR-11.3:** Provide continuous hands-free voice interaction via Web Speech API (`autoListenMode`), `PreStarterPlayer` thinking audio cues, queued `TTSPlayer` audio playback, and automatic TTS barge-in interruption when the user begins speaking (`voiceInterrupt`).
- **FR-11.4:** Provide a draggable, resizable, minimizable Picture-in-Picture (PIP) webcam overlay (`cam-panel`) with Live Vision toggle, plus an isolated `viewer.html` tab that polls `/tasks/{task_id}` every `1 s` and renders downloadable generated images or an editable content workspace (`.txt`/`.md` export and live word count). Also support CLI testing via `test.py`.

---

#### 3.2.3 Performance Requirements

##### Static Performance Requirements

Static performance requirements define fixed architectural capacities, thread-pool ceilings, payload limits, and model constants embedded in `config.py`, `app/main.py`, and service modules:

| Parameter / Constraint | Configured / Hardcoded Limit | Source Location |
|---|---|---|
| **Maximum User Message Length** | `32,000` characters (`ChatRequest.message` + textarea `maxlength`) | [app/models.py](file:///d:/PROJECTS/DEX/app/models.py#L44), [config.py](file:///d:/PROJECTS/DEX/config.py#L85), [frontend/index.html](file:///d:/PROJECTS/DEX/frontend/index.html#L91) |
| **Maximum Standalone TTS Input** | `5,000` characters (`TTSRequest.text`) | [app/models.py](file:///d:/PROJECTS/DEX/app/models.py#L72) |
| **Maximum Session ID Length** | `255` characters | [app/services/chat_service.py](file:///d:/PROJECTS/DEX/app/services/chat_service.py#L249) |
| **Maximum Vision Frame Size** | `5,000,000` bytes (`VISION_MAX_IMAGE_BYTES`, ~4.77 MB) | [config.py](file:///d:/PROJECTS/DEX/config.py#L57) |
| **RAG Document Chunking** | `CHUNK_SIZE = 1000` chars, `CHUNK_OVERLAP = 200` chars | [config.py](file:///d:/PROJECTS/DEX/config.py#L82-L83) |
| **Embedding Dimensionality & Context** | `384`-dim normalized float32 vectors (`BGE-small`), max `512` tokens, `4` ONNX intra-op threads | [app/services/onnx_embed_service.py](file:///d:/PROJECTS/DEX/app/services/onnx_embed_service.py#L26-L65), [models/embed-model/config.json](file:///d:/PROJECTS/DEX/models/embed-model/config.json#L13-L24) |
| **Conversation History Windows** | `10` turns for main LLM, `6` turns for Brain classifier, `3` turns for Realtime query extractor | [config.py](file:///d:/PROJECTS/DEX/config.py#L84), [app/services/brain_service.py](file:///d:/PROJECTS/DEX/app/services/brain_service.py#L24), [app/services/realtime_service.py](file:///d:/PROJECTS/DEX/app/services/realtime_service.py#L141) |
| **Local LLM Context Window** | `LOCAL_LLM_N_CTX = 4096` tokens; `max_tokens = 1024` completion limit | [config.py](file:///d:/PROJECTS/DEX/config.py#L63), [app/services/local_llm_service.py](file:///d:/PROJECTS/DEX/app/services/local_llm_service.py#L122) |
| **Concurrency Worker Pools** | `4` inline TTS workers (`_tts_pool`), `4` background task workers (`TaskManager._pool`), up to `6` instant-task workers | [app/main.py](file:///d:/PROJECTS/DEX/app/main.py#L485), [app/services/task_manager.py](file:///d:/PROJECTS/DEX/app/services/task_manager.py#L31), [app/services/task_executor.py](file:///d:/PROJECTS/DEX/app/services/task_executor.py#L142) |
| **TTS Sampling Rate** | `24,000 Hz` PCM WAV (`Kokoro-ONNX`) | [config.py](file:///d:/PROJECTS/DEX/config.py#L78) |
| **Background Task Retention TTL** | `TASK_TTL = 3600` seconds (1 hour) | [app/services/task_manager.py](file:///d:/PROJECTS/DEX/app/services/task_manager.py#L11) |
| **Single-User Concurrency Scope** | Designed for 1 concurrent local operator (single Uvicorn worker with in-memory `sessions` dict) | [app/main.py](file:///d:/PROJECTS/DEX/app/main.py#L5-L8), [app/services/chat_service.py](file:///d:/PROJECTS/DEX/app/services/chat_service.py#L6-L7) |

*Table 3.5: Static Performance Parameters and System Boundaries*

##### Dynamic Performance Requirements

| Performance Metric | Design Target / Timeout Bound | Observed Runtime Telemetry (`logs.txt`) |
|---|---|---|
| **Static Asset & Health Check Response** | `< 100 ms` local HTTP response (`dex.py` polls `/health` at `200 ms` intervals, timeout `60.0 s`) | `GET /health -> 200 (0.001s)`; `GET /app/ -> 200 (0.003s)`; `GET /app/script.js -> 200 (0.021s)` |
| **FAISS Vector Store Retrieval** | `< 50 ms` for $k=10$ top chunks (cached index) | `[TIMING] vector_db: 0.008s` (`8 ms`, 10 chunks retrieved) |
| **Primary Brain Classification (`Stage 1`)** | `< 1,500 ms` (`request_timeout = 15 s`) | `[BRAIN-PRIMARY] Tell me a fun fact -> general (704 ms, llm)` |
| **Cloud LLM Time-To-First-Token (TTFT)** | `< 1,500 ms` via Groq (`request_timeout = 60 s`) | `[TIMING] first_chunk: 1.029s` (via API key #2/3) |
| **End-to-End Streaming Turn Completion** | `< 3,000 ms` for short general replies | `[DEX-STREAM] general flow complete in 1.82s | chunks: 36` (`groq_stream_total: 1.103s`) |
| **Session Persistence Flush** | `< 50 ms` per JSON write (every 5 chunks) | `[TIMING] save_session_json: 0.000s` (sub-millisecond) |
| **Inline Kokoro-ONNX TTS Generation** | `< 4,000 ms` per buffered sentence (`15 s` future drain timeout) | `[TTS] Generated speech in 2455 ms` and `3225 ms` (two segments) |
| **Instant OS Task Execution Timeout** | `TASK_EXECUTION_TIMEOUT = 30 s` | Not present in `logs.txt` `[VERIFICATION REQUIRED]` |
| **Pollinations Flux Image Timeout** | `60 s` per HTTP attempt (up to `3` attempts) | Not present in `logs.txt` `[VERIFICATION REQUIRED]` |
| **Offline Local GGUF Inference Speed** | Hardware-dependent (`n_gpu_layers=-1`) | No `.gguf` file in `models/llm/` at audit time `[VERIFICATION REQUIRED]` |

*Table 3.6: Dynamic Performance Targets and Observed Runtime Telemetry*

---

### 3.3 Security Features

Although D.E.X is architected as a single-user local desktop/workstation system rather than a multi-tenant cloud service, several defensive security controls are implemented across the codebase:

1. **Path Traversal & Input Boundary Protection:**  
   `ChatService.validate_session_id()` ([app/services/chat_service.py](file:///d:/PROJECTS/DEX/app/services/chat_service.py#L237-L251)) explicitly rejects empty/whitespace IDs, null bytes (`\0`), directory traversal tokens (`..`), forward/back slashes (`/` and `\`), and strings exceeding `255` characters before constructing filesystem paths under `CHATS_DATA_DIR`. Request field lengths are strictly bounded by Pydantic (`ChatRequest.message` $\le 32,000$; `TTSRequest.text` $\le 5,000$; `task_id` $\le 32$ chars).
2. **Secret Isolation and Log Masking:**  
   API credentials (`GROQ_API_KEY`, `GROQ_API_KEY_2`, `GROQ_API_KEY_3`, `TAVILY_API_KEY`) are externalized to `.env` via `python-dotenv` and excluded from source code. Every log entry emitted during API key selection passes through `_mask_api_key()` ([app/services/groq_service.py](file:///d:/PROJECTS/DEX/app/services/groq_service.py#L143-L151)), revealing only the first 8 and last 4 characters (e.g., `gsk_1234...cdef`).
3. **API Surface Minimization:**  
   Interactive OpenAPI/Swagger schemas are explicitly disabled in production FastAPI instantiation (`docs_url=None, redoc_url=None, openapi_url=None` in [app/main.py](file:///d:/PROJECTS/DEX/app/main.py#L268-L270)), reducing automated endpoint enumeration surface.
4. **Client-Side XSS & Unsafe Navigation Defenses:**  
   In [frontend/script.js](file:///d:/PROJECTS/DEX/frontend/script.js), all user messages and streamed assistant tokens are assigned via `.textContent` rather than `.innerHTML`, search card strings are sanitized through `escapeHtml()` and `escapeAttr()`, search URLs are gated by `safeUrlForHref()` (requiring `http://` or `https://`), and outbound action tabs open via `safeOpen()` with `rel="noopener"`.
5. **Vision Payload Bounds & Magic-Byte MIME Checking:**  
   `VisionService.describe_image()` validates base64 encoding strictly (`validate=True`), enforces `VISION_MAX_IMAGE_BYTES = 5,000,000`, and determines image MIME type from binary magic headers (`PNG`, `WEBP`, fallback `JPEG`) rather than trusting client-supplied headers.
6. **Known Security Trade-Offs (Acknowledged for Transparency):**  
   - FastAPI configures `CORSMiddleware(allow_origins=["*"], allow_credentials=True)` for local multi-port convenience; binding to `0.0.0.0:8000` without authentication tokens means LAN exposure should be firewalled.
   - `FAISS.load_local(..., allow_dangerous_deserialization=True)` is used to load locally generated `index.pkl` docstores; this is safe only under the assumption that `database/vector_store/` is written solely by the local process.
   - Alpha testing (Chapter 6, `TC-12`) identified that `TaskExecutor._validate_url()` prepends `"https://"` before checking `urlparse(u).scheme`, allowing inputs like `"javascript:alert(1)"` to normalize into `"https://javascript:alert(1)"` rather than returning `None` (though client-side `safeOpen` still blocks non-`http`/`https` execution).

---

### 3.4 Reliability

Reliability in D.E.X is achieved through layered fault tolerance, automatic provider failover, graceful degradation, and atomic persistence:

1. **Multi-Key Round-Robin and Fallback Failover:**  
   `GroqService` and `VisionService` maintain parallel pools of Groq clients built from all configured `GROQ_API_KEYS`. `get_next_key_pair()` separates Brain classification keys from primary Chat keys when multiple keys are present, and `_invoke_llm` / `_stream_llm` / `_call_groq` automatically rotate to the next available key if HTTP 429 rate limits or network failures occur (as empirically logged in `logs.txt`: `Fallback succesful: API key #2/3 streamed`).
2. **Transient Error Retries:**  
   Blocking calls in `GroqService._invoke_llm` (`max_retries=2`) and `RealtimeGroqService.search_tavily` (`max_retries=3`) execute inside `with_retry()` (`app/utils/retry.py`) to absorb transient network blips.
3. **Graceful Cross-Tier Degradation:**  
   - *Brain Fallback:* If all Groq brain endpoints fail or are offline, `BrainService` degrades automatically to deterministic rule-based primary classification (`_rule_based_primary`), fast webcam rules (`rule-fast`), and regex task payload extraction.
   - *Embedding Fallback:* `VectorStoreService` uses `OnnxEmbeddings` by default and falls back to `HuggingFaceEmbeddings` (PyTorch) if `model.onnx` is absent.
   - *Content Generation Fallback:* `TaskExecutor._do_content()` invokes `GroqService` first and falls back automatically to `LocalLlmService` if Groq raises an error or returns insufficient text.
   - *Search Degradation:* If `TAVILY_API_KEY` is unset or Tavily times out, `RealtimeGroqService` returns empty search context and allows the LLM to answer from parametric + vector memory rather than crashing the turn.
4. **Crash-Resilient Session Persistence:**  
   During streaming, `ChatService` flushes active conversation JSON to disk every `SAVE_EVERY_N_CHUNKS = 5` chunks under a thread lock (`self._save_lock`) with up to 3 `OSError` retries, ensuring partial replies survive mid-stream aborts or unexpected termination.
5. **Repetition Loop Guard & Process Cleanup:**  
   `GroqService` monitors generated text every 200 characters for trailing 100-character blocks repeated $\ge 3$ times (`_detect_repetition_loop`), halting runaway generation cleanly. On desktop close, `dex.py` enforces tree termination (`taskkill /F /T /PID`) and `app/main.py` shuts down thread pools and saves all active sessions.

---

### 3.5 Cost Estimation Using DFP

To forecast software size, development effort, schedule duration, and cost early in the Inception phase prior to full-scale coding, **Albrecht's Design Function Point (DFP) Analysis** [8] (standardized under IFPUG methodology) is applied to the D.E.X SRS.

```mermaid
flowchart LR
    EXT_U["User / Operator\n(Text, Voice, Webcam, UI)"]
    EXT_G["Groq Cloud LLMs & VLM"]
    EXT_T["Tavily Web Search API"]
    EXT_P["Pollinations.ai Flux API"]
    EXT_OS["Windows OS & Win32 Shell"]
    EXT_M["Pre-trained Model Weights\n(Kokoro, BGE ONNX, GGUF)"]

    subgraph BOUNDARY["D.E.X System Boundary (162 UFP / 184.68 DFP)"]
        EI["7 External Inputs (EI)"]
        EO["6 External Outputs (EO)"]
        EQ["6 External Inquiries (EQ)"]
        ILF["6 Internal Logical Files (ILF)"]
    end

    EXT_U -->|"EI: Chat, Voice, Camera, Mode, TTS, Settings"| BOUNDARY
    BOUNDARY -->|"EO: SSE Stream, WAV Audio, Images, Content, OS Actions, Orb"| EXT_U
    BOUNDARY <-->|"EQ: History, Health, Mode, Task Poll, Search Cards"| EXT_U
    EXT_G & EXT_T & EXT_P & EXT_OS & EXT_M <-->|"5 External Interface Files (EIF)"| BOUNDARY
```

*Figure 3.1: D.E.X System Boundary Diagram for Function Point Identification*

#### Function Point Identification and Complexity Assessment

| FP Type | ID | Component / Function Description | Complexity | Weight |
|---|---|---|---|---|
| **EI** | EI-1 | Unified Multimodal Chat & Vision Input (`POST /chat/dex/stream`) | High | 6 |
| **EI** | EI-2 | General Chat Input (`POST /chat`, `POST /chat/stream`) | Average | 4 |
| **EI** | EI-3 | Realtime Search Chat Input (`POST /chat/realtime`, `POST /chat/realtime/stream`) | Average | 4 |
| **EI** | EI-4 | Execution Mode Switch Input (`POST /api/mode`) | Low | 3 |
| **EI** | EI-5 | On-Demand Text-to-Speech Request (`POST /tts`) | Low | 3 |
| **EI** | EI-6 | Client Voice STT, Live Camera Frame Capture & Settings Toggles | Average | 4 |
| **EI** | EI-7 | Personal Learning Corpus Ingestion (`database/learning_data/*.txt`) | Average | 4 |
| **EO** | EO-1 | SSE Token, Activity Telemetry & Task Dispatch Stream (`_stream_generator`) | High | 7 |
| **EO** | EO-2 | Inline & Standalone Kokoro-ONNX 24 kHz Neural TTS Audio Output | Average | 5 |
| **EO** | EO-3 | Generated AI Image Output (`/tasks/{task_id}/image` + `viewer.html`) | Average | 5 |
| **EO** | EO-4 | Generated Editable Content Output (`viewer.html` + `.txt`/`.md` Export) | Average | 5 |
| **EO** | EO-5 | Desktop OS, Win32 Media, Screenshot & Web Action Execution | High | 7 |
| **EO** | EO-6 | WebGL 3D Orb & Splash Progress Telemetry (`OrbRenderer` + `splash.html`) | Low | 4 |
| **EQ** | EQ-1 | Session Chat History Inquiry (`GET /chat/history/{session_id}`) | Low | 3 |
| **EQ** | EQ-2 | System Service Health Inquiry (`GET /health`) | Low | 3 |
| **EQ** | EQ-3 | Active Execution Mode & Local GGUF Status Inquiry (`GET /api/mode`) | Low | 3 |
| **EQ** | EQ-4 | Asynchronous Background Task Status Inquiry (`GET /tasks/{task_id}`) | Low | 3 |
| **EQ** | EQ-5 | API Metadata & Root Route Inquiry (`GET /api`, `GET /`) | Low | 3 |
| **EQ** | EQ-6 | Live Tavily Search Results Sidebar Card Inquiry (`search_results` widget) | Average | 4 |
| **ILF** | ILF-1 | Persistent JSON Chat Session Store (`chats_data/*.json` + `ChatService.sessions`) | Average | 10 |
| **ILF** | ILF-2 | Personal Learning Knowledge Files (`userdata.txt`, `userinterest.txt`, `system_context.txt`) | Low | 7 |
| **ILF** | ILF-3 | FAISS Vector Store & MD5 Cache (`index.faiss`, `index.pkl`, `cache_sig.txt`) | High | 15 |
| **ILF** | ILF-4 | Camera & Desktop Screenshot Media Store (`database/camera_captures/`) | Low | 7 |
| **ILF** | ILF-5 | Volatile Background Task Registry (`TaskManager._tasks`) | Low | 7 |
| **ILF** | ILF-6 | Client Preferences (`localStorage`) & Starter MP3 Cache (`frontend/audio/`) | Low | 7 |
| **EIF** | EIF-1 | Groq Cloud LLM & Vision Inference API (`openai/gpt-oss-*`, `qwen3.8-27b`) | Average | 7 |
| **EIF** | EIF-2 | Tavily Real-Time Web Search API | Low | 5 |
| **EIF** | EIF-3 | Pollinations.ai Flux Image Generation Service | Low | 5 |
| **EIF** | EIF-4 | Local Pre-Trained ONNX/GGUF Model Files (`kokoro.onnx`, `model.onnx`, `.gguf`) | Average | 7 |
| **EIF** | EIF-5 | Windows Win32 Shell & `user32`/`shell32` System APIs | Low | 5 |

*Table 3.7: Function Point Component Identification and Complexity Classification*

#### Function Point Calculations

Using standard IFPUG Unadjusted Function Point (UFP) complexity weights:

$$\text{UFP} = \sum_{c \in \{\text{EI, EO, EQ, ILF, EIF}\}} \left( N_{c,\text{Low}} \cdot W_{c,\text{Low}} + N_{c,\text{Avg}} \cdot W_{c,\text{Avg}} + N_{c,\text{High}} \cdot W_{c,\text{High}} \right)$$

| Function Type | Low Count (Weight) | Average Count (Weight) | High Count (Weight) | Total Count | Subtotal UFP |
|---|---|---|---|---|---|
| **External Inputs (EI)** | 2 (× 3 = 6) | 4 (× 4 = 16) | 1 (× 6 = 6) | 7 | **28** |
| **External Outputs (EO)** | 1 (× 4 = 4) | 3 (× 5 = 15) | 2 (× 7 = 14) | 6 | **33** |
| **External Inquiries (EQ)** | 5 (× 3 = 15) | 1 (× 4 = 4) | 0 (× 6 = 0) | 6 | **19** |
| **Internal Logical Files (ILF)** | 4 (× 7 = 28) | 1 (× 10 = 10) | 1 (× 15 = 15) | 6 | **53** |
| **External Interface Files (EIF)** | 3 (× 5 = 15) | 2 (× 7 = 14) | 0 (× 10 = 0) | 5 | **29** |
| **Total Unadjusted Function Points (UFP)** | **15** | **11** | **4** | **30** | **162** |

*Table 3.8: Unadjusted Function Points (UFP) Computation Matrix*

Next, the 14 General System Characteristics (GSCs) are rated on an integer scale from $0$ (No influence) to $5$ (Strong, pervasive influence) to compute the Total Degree of Influence ($\text{TDI}$) and Value Adjustment Factor ($\text{VAF}$):

| # | General System Characteristic | Rating ($0$–$5$) | Technical Justification |
|---|---|---|---|
| 1 | Data Communications | 4 | HTTP REST, bidirectional SSE streaming, external Groq/Tavily/Pollinations APIs |
| 2 | Distributed Data Processing | 2 | Hybrid local/cloud inference split + multi-threaded worker pools |
| 3 | Performance | 4 | Sub-10 ms FAISS lookup, pre-warmed Kokoro-ONNX, parallel inline TTS |
| 4 | Heavily Used Configuration | 3 | Single-user workstation sharing RAM/CPU/GPU across ONNX, GGUF, WebGL |
| 5 | Transaction Rate | 3 | Interactive conversational bursts, 1.5 s polling, real-time audio frames |
| 6 | Online Data Entry | 4 | Live chat, browser Web Speech STT, live webcam PIP capture |
| 7 | End-User Efficiency | 5 | Voice barge-in interruption, starter audio cues, prompt chips, WebGL feedback |
| 8 | Online Update | 3 | Real-time JSON session flushes, dynamic mode toggle, `localStorage` persistence |
| 9 | Complex Processing | 4 | Two-stage cognitive LLM routing, RAG cosine search, ONNX pooling, GLSL Simplex noise |
| 10 | Reusability | 4 | Dependency-injected services, `RealtimeGroqService(GroqService)`, `OrbRenderer` |
| 11 | Installation Ease | 3 | `pip install -r requirements.txt`, `.env` setup, manual placement of model weights |
| 12 | Operational Ease | 4 | `dex.py` automated startup/health polling/shutdown, MD5 vector auto-rebuild |
| 13 | Multiple Sites | 2 | Designed for single-user localhost deployment, configurable via `.env` |
| 14 | Facilitate Change | 4 | Decoupled providers, `.env` model switching, deterministic fallback paths |
| | **Total Degree of Influence ($\text{TDI}$)** | **49** | Sum of ratings across all 14 characteristics |

*Table 3.9: General System Characteristics (GSC) and Degree of Influence Assessment*

$$\text{VAF} = 0.65 + (0.01 \times \text{TDI}) = 0.65 + (0.01 \times 49) = 1.14$$

$$\text{DFP} = \text{UFP} \times \text{VAF} = 162 \times 1.14 = 184.68 \text{ Function Points}$$

#### Estimated Development Effort and Cost (DFP-Based)

**Assumptions:**
1. **Language Gearing Factor (Backfiring):** Standard industry gearing factors estimate ~53 LOC/FP for Python and ~47 LOC/FP for modern JavaScript/HTML/CSS. Assuming an anticipated 50% Python backend and 50% web frontend split at the Inception stage gives a blended gearing factor of $G = 50\text{ LOC/FP}$.
2. **Cost Estimation Model:** Basic **COCOMO (Organic Mode)** [9] ($a = 2.4$, $b = 1.05$, $c = 2.5$, $d = 0.38$) is selected as appropriate for a cohesive 4-member engineering team developing a well-scoped application with familiar web and Python toolchains.
3. **Labor Rate Benchmark:** An illustrative academic/entry-level Indian software engineering cost rate of $\text{₹}35,000\text{ per Person-Month}$ is assumed for financial translation (`[VERIFICATION REQUIRED]` if the institution prescribes an alternate standard rate). Note that COCOMO predicts full commercial-grade lifecycle effort (including formal documentation, testing, and integration overhead).

**Step-by-Step Calculations:**

$$\text{Predicted Size (LOC)} = \text{DFP} \times G = 184.68 \times 50 = 9,234\text{ LOC} = 9.234\text{ KLOC}$$

$$\text{Effort } (E_{\text{DFP}}) = a \times (\text{KLOC})^{b} = 2.4 \times (9.234)^{1.05} = 2.4 \times 10.3195 = 24.77\text{ Person-Months}$$

$$\text{Schedule Duration } (\text{TDEV}_{\text{DFP}}) = c \times (E_{\text{DFP}})^{d} = 2.5 \times (24.77)^{0.38} = 2.5 \times 3.3833 = 8.46\text{ Months}$$

$$\text{Average Staffing } (N_{\text{DFP}}) = \frac{E_{\text{DFP}}}{\text{TDEV}_{\text{DFP}}} = \frac{24.77}{8.46} = 2.93 \approx 3\text{ Developers}$$

$$\text{Estimated Cost } (C_{\text{DFP}}) = E_{\text{DFP}} \times \text{Rate} = 24.77 \times \text{₹}35,000 = \text{₹}866,839.41$$

*(Note: Unrounded floating-point intermediate precision `24.76684 PM * 35,000` yields `₹866,839.41`; using 2-decimal rounded `24.77 * 35,000` gives `₹866,950.00`. Exact unrounded arithmetic is retained across Tables 3.10, 6.6, and 6.7 for strict comparative consistency.)*

| Estimation Metric | Formula / Parameter | Computed Value |
|---|---|---|
| **Unadjusted Function Points ($\text{UFP}$)** | $\sum (\text{Count} \times \text{Weight})$ | `162` |
| **Value Adjustment Factor ($\text{VAF}$)** | $0.65 + 0.01 \times 49$ | `1.14` |
| **Design Function Points ($\text{DFP}$)** | $162 \times 1.14$ | `184.68 FP` |
| **Projected Code Size ($\text{KLOC}_{\text{DFP}}$)** | $(184.68 \times 50) / 1000$ | `9.234 KLOC` |
| **Estimated Effort ($E_{\text{DFP}}$)** | $2.4 \times (9.234)^{1.05}$ | `24.77 PM` |
| **Estimated Duration ($\text{TDEV}_{\text{DFP}}$)** | $2.5 \times (24.77)^{0.38}$ | `8.46 Months` |
| **Average Team Size ($N_{\text{DFP}}$)** | $E_{\text{DFP}} / \text{TDEV}_{\text{DFP}}$ | `2.93 Persons` |
| **Estimated Project Cost ($C_{\text{DFP}}$)** | $E_{\text{DFP}} \times \text{₹}35,000/\text{PM}$ | `₹866,839.41` |

*Table 3.10: DFP-Based Size, Effort, Schedule, and Cost Estimation Summary*

---

## Chapter 4: Elaboration Phase (Detailed Design)

### 4.1 Object Model

#### 4.1.1 Object Classes

The D.E.X architecture employs an object-oriented service-layer pattern in Python combined with Pydantic data-transfer schemas, Python dataclasses, and modular ES6 JavaScript UI classes. Inspection of the repository identifies **20 concrete classes** (plus 1 custom exception class) partitioned across five architectural roles:

1. **Core Orchestration & Cognitive Services:** `ChatService`, `BrainService`, `GroqService`, `RealtimeGroqService`, `LocalLlmService`, `VisionService`
2. **Retrieval, Embedding & Speech Services:** `VectorStoreService`, `OnnxEmbeddings`, `TTS_Service`
3. **Automation & Background Concurrency:** `TaskExecutor`, `TaskManager`, `TaskEntry`, `TaskResponse`
4. **API Schemas, Middleware & Stream Logging:** `ChatMessage`, `ChatRequest`, `ChatResponse`, `ChatHistory`, `TTSRequest`, `ModeUpdateRequest`, `ModeResponse`, `TimingMiddleware`, `TeeStream`, `AllGroqApisFailedError`
5. **Client Presentation & Audio/Graphics Controllers (`frontend/`):** `OrbRenderer`, `TTSPlayer`, `PreStarterPlayer`

```mermaid
classDiagram
    class ChatService {
        +GroqService groq_service
        +RealtimeGroqService realtime_service
        +BrainService brain_service
        +TaskExecutor task_executor
        +VisionService vision_service
        +TaskManager task_manager
        +LocalLlmService local_llm_service
        +str active_mode
        +Dict~str,List~ sessions
        -Lock _save_lock
        +set_mode(mode) str
        +get_mode() str
        +validate_session_id(session_id) bool
        +get_or_create_session(session_id) str
        +load_session_from_disk(session_id) bool
        +save_chat_session(session_id, log_timing) void
        +add_message(session_id, role, content) void
        +format_history_for_llm(session_id, exclude_last) list
        +process_message(session_id, user_message, mode) str
        +process_dex_message_stream(session_id, user_message, imgbase64) Iterator
    }

    class BrainService {
        +GroqService groq_service
        -list _llms
        -list _last_task_decisions
        +classify_primary(user_message, chat_history, key_index) tuple
        +classify_task(user_message, chat_history, key_index) tuple
        +classify(user_message, chat_history, key_index) tuple
        +extract_task_payloads(user_message, task_types, chat_history) list
    }

    class GroqService {
        +list llms
        +VectorStoreService vector_store_service
        +get_response(question, chat_history, key_start_index) str
        +stream_response(question, chat_history, key_start_index) Iterator
        #_build_prompt_and_messages(question, chat_history, extra_system_parts, mode_addendum) tuple
        #_invoke_llm(prompt, messages, question, key_start_index) str
        #_stream_llm(prompt, messages, question, key_start_index) Iterator
    }

    class RealtimeGroqService {
        +TavilyClient tavily_client
        -ChatGroq _fast_llm
        +search_tavily(query, num_results) tuple
        +prefetch_web_search(question, chat_history) tuple
        +get_response(question, chat_history, key_start_index) str
        +stream_response(question, chat_history, key_start_index) Iterator
    }

    class LocalLlmService {
        +VectorStoreService vector_store_service
        +Llama llm
        +Path model_path
        +bool is_loaded
        +is_available() bool
        +get_response(question, chat_history) str
        +stream_response(question, chat_history) Iterator
    }

    class VectorStoreService {
        +Embeddings embeddings
        +RecursiveCharacterTextSplitter text_splitter
        +FAISS vector_store
        -dict _retriever_cache
        +load_learning_data() list
        +load_chat_history() list
        +create_vector_store() FAISS
        +save_vector_store() void
        +get_retriever(k) VectorStoreRetriever
        +similarity_search(query, k) list
    }

    class Embeddings {
        <<abstract>>
        +embed_documents(texts)* list
        +embed_query(text)* list
    }

    class OnnxEmbeddings {
        +Path model_dir
        +Tokenizer tokenizer
        +InferenceSession session
        +embed_documents(texts, batch_size) list
        +embed_query(text) list
    }

    class VisionService {
        -list _groq_clients
        -int _key_index
        +describe_image(img_base64, prompt) str
        -_call_groq(messages) str
    }

    class TaskExecutor {
        +GroqService groq_service
        +LocalLlmService local_llm_service
        +execute(intents, chat_history) TaskResponse
        +generate_image(payload) tuple
        +generate_content(payload, chat_history) str
        +launch_app(payload) dict
        +execute_system_control(payload) dict
        +execute_media_control(payload) dict
    }

    class TaskManager {
        +TaskExecutor task_executor
        -Dict~str,TaskEntry~ _tasks
        +Lock lock
        -ThreadPoolExecutor _pool
        +submit(intent_type, payload, chat_history) str
        +get(task_id) TaskEntry
        +get_serializable(task_id) dict
        +cleanup_old() void
        +shutdown() void
    }

    class TaskEntry {
        +str task_id
        +str status
        +str task_type
        +str label
        +str prompt
        +dict result
        +str error
        +float created_at
        +bytes image_bytes
    }

    class TaskResponse {
        +str text
        +list wopens
        +list plays
        +list images
        +list contents
        +list googlesearches
        +list youtubesearches
        +list apps
        +list system_actions
        +dict cam
        +to_actions_dict() dict
    }

    class TTS_Service {
        +Path model_path
        +Path voices_path
        +str default_voice
        +Kokoro kokoro
        +init_model() void
        +synthesize(text, voice, speed) bytes
        +generate(text, output_path, voice, speed) bool
    }

    class ChatHistory {
        +str session_id
        +List~ChatMessage~ messages
    }

    class ChatMessage {
        +str role
        +str content
    }

    GroqService <|-- RealtimeGroqService : extends
    Embeddings <|-- OnnxEmbeddings : implements
    ChatService o-- GroqService
    ChatService o-- RealtimeGroqService
    ChatService o-- BrainService
    ChatService o-- LocalLlmService
    ChatService o-- VisionService
    ChatService o-- TaskExecutor
    ChatService o-- TaskManager
    ChatService *-- ChatMessage
    ChatHistory *-- ChatMessage
    GroqService --> VectorStoreService
    LocalLlmService --> VectorStoreService
    VectorStoreService *-- Embeddings
    TaskManager *-- TaskEntry
    TaskManager --> TaskExecutor
    TaskExecutor ..> TaskResponse : creates
    TaskExecutor --> GroqService
    TaskExecutor --> LocalLlmService
```

*Figure 4.1: UML Class Diagram of D.E.X Backend Services and Data Models*

#### 4.1.2 Data Dictionary

Tables 4.1 and 4.2 provide the complete Data Dictionary covering every attribute, data type, and method signature observed in the backend and frontend source files.

| Class Name (Module) | Attributes & Data Types | Methods & Functionalities |
|---|---|---|
| **`ChatMessage`** (`app/models.py`) | `role: str`, `content: str` | Inherits `pydantic.BaseModel`; represents one chronological user/assistant turn |
| **`ChatRequest`** (`app/models.py`) | `message: str` (1–32,000 chars), `session_id: Optional[str]`, `imgbase64: Optional[str]`, `tts: bool = False`, `mode: Optional[str]` | Validates incoming POST payloads for `/chat`, `/chat/stream`, `/chat/realtime`, `/chat/dex/stream` |
| **`ChatResponse`** (`app/models.py`) | `response: str`, `session_id: str` | Serializes non-streaming JSON response bodies |
| **`ChatHistory`** (`app/models.py`) | `session_id: str`, `messages: List[ChatMessage]` | Models disk-persisted session structure in `database/chats_data/*.json` |
| **`TTSRequest`** (`app/models.py`) | `text: str` (1–5,000 chars) | Schema definition for TTS text length constraints |
| **`ModeUpdateRequest` / `ModeResponse`** (`app/models.py`) | `mode: str`, `local_available: bool`, `local_model: Optional[str]` | Validates mode updates and reports active mode plus GGUF model readiness |
| **`TimingMiddleware`** (`app/main.py`) | Inherits `BaseHTTPMiddleware` | `async dispatch(request, call_next)`: logs method, path, HTTP status, and elapsed duration in seconds |
| **`TeeStream`** (`app/utils/logger.py`) | `original_stream: TextIO`, `file_path: str` | `write(message)`, `flush()`, `isatty()`, `fileno()`: mirrors `stdout`/`stderr` output to `logs.txt` |
| **`AllGroqApisFailedError`** (`app/services/groq_service.py`) | Inherits `Exception` | Custom domain exception mapped to HTTP 503 when all Groq API keys fail |
| **`ChatService`** (`app/services/chat_service.py`) | `groq_service`, `realtime_service`, `brain_service`, `task_executor`, `vision_service`, `task_manager`, `local_llm_service`, `active_mode: str`, `sessions: Dict[str, List[ChatMessage]]`, `_save_lock: threading.Lock` | `set_mode()`, `get_mode()`, `load_session_from_disk()`, `validate_session_id()`, `get_or_create_session()`, `add_message()`, `get_chat_history()`, `format_history_for_llm()`, `process_message()`, `process_realtime_message()`, `process_message_stream()`, `process_realtime_message_stream()`, `process_dex_message_stream()`, `save_chat_session()` |
| **`BrainService`** (`app/services/brain_service.py`) | `groq_service`, `_llms: List[ChatGroq]`, `_last_task_decisions: List[Tuple[str, str]]`, `SITE_MAP: dict` | `classify_primary()`, `classify_task()`, `classify()`, `extract_task_payloads()`, `_resolve_open_query()`, `_resolve_correction()`, `_build_context()`, `_clean_thinking()`, `_run_llm()`, `_run_llm_structured()`, `_parse_task_decisions()`, `_rule_based_primary()`, `_rule_based_task()`, `_strip_filler()`, `_extract_payload()`, `_extract_urls()`, `_extract_play_query()`, `_extract_image_prompt()`, `_extract_search_query()`, `_extract_content_prompt()` |
| **`GroqService`** (`app/services/groq_service.py`) | `llms: List[ChatGroq]`, `vector_store_service: VectorStoreService` | `_invoke_llm()`, `_stream_llm()`, `_build_prompt_and_messages()`, `get_response()`, `stream_response()` |
| **`RealtimeGroqService`** (`app/services/realtime_service.py`) | Inherits `GroqService`; adds `tavily_client: Optional[TavilyClient]`, `_fast_llm: Optional[ChatGroq]` | `_extract_search_query()`, `search_tavily()`, `get_response()`, `prefetch_web_search()`, `stream_response()` |
| **`LocalLlmService`** (`app/services/local_llm_service.py`) | `vector_store_service: VectorStoreService`, `llm: Optional[Llama]`, `model_path: Optional[Path]`, `is_loaded: bool` | `_find_and_load_model()`, `is_available()`, `_build_messages()`, `get_response()`, `stream_response()` |
| **`VectorStoreService`** (`app/services/vector_store.py`) | `embeddings: Embeddings`, `text_splitter: RecursiveCharacterTextSplitter`, `vector_store: Optional[FAISS]`, `_retriever_cache: dict` | `load_learning_data()`, `load_chat_history()`, `_compute_data_signature()`, `create_vector_store()`, `save_vector_store()`, `get_retriever(k)`, `similarity_search(query, k)` |
| **`OnnxEmbeddings`** (`app/services/onnx_embed_service.py`) | `model_dir: Path`, `tokenizer: Tokenizer`, `session: ort.InferenceSession` | `_embed_batch(batch_texts)`, `embed_documents(texts, batch_size)`, `embed_query(text)` |
| **`VisionService`** (`app/services/vision_service.py`) | `_groq_clients: List[Groq]`, `_key_index: int` | `describe_image(img_base64, prompt)`, `_call_groq(messages)` |
| **`TaskResponse`** (`app/services/task_executor.py`) | `text: str`, `wopens: List[str]`, `plays: List[str]`, `images: List[str]`, `contents: List[str]`, `googlesearches: List[str]`, `youtubesearches: List[str]`, `apps: List[dict]`, `system_actions: List[dict]`, `cam: Optional[dict]` | `to_actions_dict()`: normalizes multi-intent execution outputs into SSE `actions` dictionary |
| **`TaskExecutor`** (`app/services/task_executor.py`) | `groq_service`, `local_llm_service` | `execute()`, `generate_image()`, `generate_content()`, `launch_app()`, `execute_system_control()`, `execute_media_control()`, `_url_to_display_name()`, `_build_conversational_response()`, `_validate_url()`, `_do_launch_app()`, `_do_system_control()`, `_do_media_control()`, `_do_open()`, `_do_play()`, `_do_generate_image()`, `_generate_pollinations()`, `_do_content()`, `_do_google_search()`, `_do_youtube_search()` |
| **`TaskEntry`** (`app/services/task_manager.py`) | `task_id: str`, `status: str`, `task_type: str`, `label: str`, `prompt: str`, `result: Optional[Dict[str, Any]]`, `error: Optional[str]`, `created_at: float`, `image_bytes: Optional[bytes]` | Dataclass holding background job state and binary PNG buffer |
| **`TaskManager`** (`app/services/task_manager.py`) | `task_executor: TaskExecutor`, `_tasks: Dict[str, TaskEntry]`, `lock: threading.Lock`, `_pool: ThreadPoolExecutor(4)` | `submit()`, `get()`, `get_serializable()`, `_run()`, `cleanup_old()`, `shutdown()` |
| **`TTS_Service`** (`app/services/tts_service.py`) | `model_path: Path`, `voices_path: Path`, `default_voice: str`, `kokoro: Optional[Kokoro]` | `init_model()`, `synthesize(text, voice, speed)`, `generate(text, output_path, voice, speed)` |

*Table 4.1: Data Dictionary — Backend Service Classes, Data Models, and Utilities*

| Class Name (Module) | Attributes & Data Types | Methods & Functionalities |
|---|---|---|
| **`OrbRenderer`** (`frontend/orb.js`) | `container: HTMLElement`, `hue: number`, `hoverIntensity: number`, `bgColor: number[3]`, `targetHover: number`, `currentHover: number`, `currentRot: number`, `lastTs: number`, `canvas: HTMLCanvasElement`, `gl: WebGLRenderingContext`, `pgm: WebGLProgram`, `u: object` | `_compile(type, src)`, `_build()`, `_resize()`, `_loop(ts)`, `setActive(active)`, `destroy()`: compiles vertex/fragment GLSL shaders with 3D Simplex noise and YIQ hue rotation; animates 60 FPS orb canvas |
| **`PreStarterPlayer`** (`frontend/script.js`) | `audio: HTMLAudioElement`, `_currentPlayPromise: Promise` | `play(onComplete)`, `stop()`: selects a cached base64 MP3 cue from `PRE_STARTER_CACHE` (`starter_1`..`starter_10`) and plays it immediately on request submission |
| **`TTSPlayer`** (`frontend/script.js`) | `queue: string[]`, `playing: boolean`, `enabled: boolean`, `stopped: boolean`, `audio: HTMLAudioElement`, `_loopId: number`, `onPlaybackComplete: Function` | `unlock()`, `enqueue(base64Audio)`, `stop(triggerComplete)`, `reset()`, `_playLoop()`, `_playB64(b64)`: unlocks browser autoplay, plays queued base64 audio segments sequentially, activates `OrbRenderer`, and restarts speech listening upon completion |

*Table 4.2: Data Dictionary — Frontend JavaScript Classes (`orb.js` and `script.js`)*

#### 4.1.3 Association Between Classes

| Source Class | Target Class | Relationship Type | Multiplicity | Role / Mechanism |
|---|---|---|---|---|
| `ChatService` | `GroqService`, `RealtimeGroqService`, `BrainService`, `LocalLlmService`, `VisionService`, `TaskExecutor`, `TaskManager` | Aggregation (Constructor DI) | `1` to `0..1` (except `GroqService` `1..1`) | `ChatService` orchestrates routing, inference, vision, and task execution without owning service lifecycle |
| `ChatService` | `ChatMessage` | Composition | `1` to `0..*` | `sessions[session_id]` owns ordered `ChatMessage` turn lists |
| `ChatHistory` | `ChatMessage` | Composition | `1` to `0..*` | Pydantic serialization wrapper for persistent JSON chat files |
| `GroqService` | `VectorStoreService` | Association | `1` to `1` | Queries `get_retriever(k=10)` during `_build_prompt_and_messages()` |
| `LocalLlmService` | `VectorStoreService` | Association | `1` to `1` | Queries `similarity_search(question, k=3)` during `_build_messages()` |
| `VectorStoreService` | `OnnxEmbeddings` / `HuggingFaceEmbeddings` | Composition | `1` to `1` | Owns active `Embeddings` instance for FAISS indexing and search |
| `TaskManager` | `TaskEntry` | Composition | `1` to `0..*` | Manages lifecycle and TTL expiration of background job entries in `_tasks` |
| `TaskManager` | `TaskExecutor` | Association | `1` to `1` | Delegates `generate_image()` and `generate_content()` inside `bg-task` worker threads |
| `TaskExecutor` | `TaskResponse` | Dependency (Creates) | `1` to `1` (per call) | Instantiates and returns aggregated instant-task action dictionary |
| `TaskExecutor` | `GroqService`, `LocalLlmService` | Association | `1` to `0..1` | Invokes `GroqService` for content writing with fallback to `LocalLlmService` |
| `BrainService` | `GroqService` | Association | `1` to `0..1` | Optional reference alongside internal `_llms` (`ChatGroq` instances) |
| `TTSPlayer` | `OrbRenderer` | Association (Callback/Global) | `1` to `1` | Triggers `orb.setActive(true/false)` while queued TTS audio plays |

*Table 4.3: Inter-Class Association and Dependency Relationships*

#### 4.1.4 Simplifying Object Classes Using Inheritance

D.E.X applies inheritance selectively where behavioral specialization eliminates code duplication while preserving polymorphism, and avoids unnecessary inheritance hierarchies where interfaces are simpler via duck typing:

1. **LLM Pipeline Extension (`RealtimeGroqService` $\rightarrow$ `GroqService`):**  
   `RealtimeGroqService` subclasses `GroqService` (`app/services/realtime_service.py` line 53). Rather than duplicating Groq client instantiation, API-key round-robin/fallback (`_invoke_llm`, `_stream_llm`), repetition-loop detection, FAISS RAG retrieval, and prompt template compilation (`_build_prompt_and_messages`), `RealtimeGroqService` inherits the entire base implementation. It injects Tavily web results cleanly through the base class's `extra_system_parts` and `mode_addendum` parameters, adding only `_extract_search_query()` and `search_tavily()`.
2. **Polymorphic Embedding Strategy (`OnnxEmbeddings` $\rightarrow$ `langchain_core.embeddings.Embeddings`):**  
   `OnnxEmbeddings` subclasses LangChain's abstract `Embeddings` interface (`app/services/onnx_embed_service.py` line 20), implementing `embed_documents()` and `embed_query()`. This allows `VectorStoreService` and `FAISS.from_documents()` / `FAISS.load_local()` to consume either lightweight ONNX Runtime inference or PyTorch `HuggingFaceEmbeddings` transparently without conditional branches at retrieval call sites.
3. **Schema Validation Hierarchy (`app/models.py`):**  
   All seven DTO classes (`ChatMessage`, `ChatRequest`, `ChatResponse`, `ChatHistory`, `TTSRequest`, `ModeUpdateRequest`, `ModeResponse`) inherit from `pydantic.BaseModel`, consolidating JSON parsing, type coercion, and constraint enforcement (`Field(min_length=..., max_length=...)`) in FastAPI's validation pipeline.
4. **Framework Hooks (`TimingMiddleware` $\rightarrow$ `BaseHTTPMiddleware`, `AllGroqApisFailedError` $\rightarrow$ `Exception`):**  
   Standard Starlette middleware and custom exception inheritance ensure clean ASGI request interception and HTTP 503 error mapping.
5. **Deliberate Composition Over Inheritance (`LocalLlmService`):**  
   `LocalLlmService` intentionally does *not* inherit from `GroqService` because `llama-cpp-python` uses local C++ `Llama.create_chat_completion()` dictionaries rather than LangChain `ChatGroq` chains or Groq API key rotation. Instead, `LocalLlmService` exposes matching `get_response()` and `stream_response()` signatures, allowing `ChatService` to switch providers cleanly via duck typing.

#### 4.1.5 Grouping Classes into Modules

| Package / Directory | Module File | Contained Classes / Symbols | Architectural Responsibility |
|---|---|---|---|
| **Root Launchers & Config** | `dex.py`, `run.py`, `config.py`, `test.py` | Launcher lifecycle functions, `_load_groq_api_keys`, `_parse_tts_speed`, `load_user_context`, CLI tester | Desktop PyWebView host, Uvicorn boot, `.env` settings, CLI verification |
| **`app` (API Layer)** | `app/main.py`, `app/models.py`, `app/generate_thinking_audio.py` | `TimingMiddleware`, `ChatMessage`, `ChatRequest`, `ChatResponse`, `ChatHistory`, `TTSRequest`, `ModeUpdateRequest`, `ModeResponse`, `_stream_generator`, `_tts_pool` | FastAPI lifespan, REST/SSE routing, sentence buffering, startup MP3 cue builder |
| **`app.services` (Cognitive & Execution)** | `brain_service.py`, `chat_service.py`, `decision_types.py`, `groq_service.py`, `realtime_service.py`, `local_llm_service.py`, `vision_service.py`, `vector_store.py`, `onnx_embed_service.py`, `tts_service.py`, `task_executor.py`, `task_manager.py` | `BrainService`, `ChatService`, `GroqService`, `AllGroqApisFailedError`, `RealtimeGroqService`, `LocalLlmService`, `VisionService`, `VectorStoreService`, `OnnxEmbeddings`, `TTS_Service`, `TaskExecutor`, `TaskResponse`, `TaskManager`, `TaskEntry` | Intent classification, session management, cloud/local inference, Tavily search, RAG, TTS, vision, OS & background tasks |
| **`app.utils` (Shared Helpers)** | `key_rotation.py`, `logger.py`, `retry.py`, `time_info.py` | `TeeStream`, `setup_file_logging`, `get_next_key_pair`, `with_retry`, `get_time_information` | Dual stdout/file logging, key index pairing, retry loop, time formatting |
| **`frontend` (Client UI)** | `index.html`, `splash.html`, `viewer.html`, `script.js`, `orb.js`, `style.css` | `OrbRenderer`, `PreStarterPlayer`, `TTSPlayer`, SSE reader, camera PIP & Web Speech handlers | WebGL visualization, voice/camera UX, SSE consumption, result viewer |

*Table 4.4: Package and Module Grouping Across D.E.X*

#### 4.1.6 Object Diagram

Figure 4.2 depicts a concrete runtime object instance snapshot captured during an active session (`721e3316-59e3-4010-b742-1b331ecfdd93` observed in `database/chats_data/`) alongside a concurrent background image task instance.

```mermaid
flowchart LR
    CS["chat_service : ChatService\nactive_mode = 'online'\nsessions count = 1 active"]
    SESS["session_721e : List\nid = '721e3316-59e3-4010-b742-1b331ecfdd93'"]
    M1["msg1 : ChatMessage\nrole = 'user'\ncontent = 'Tell me a fun fact'"]
    M2["msg2 : ChatMessage\nrole = 'assistant'\ncontent = 'Boss, a day on Venus...'"]

    BRAIN["brain_service : BrainService\n_llms = 3 ChatGroq instances\nmodel = 'openai/gpt-oss-20b'"]
    GROQ["groq_service : GroqService\nllms = 3 ChatGroq instances\nmodel = 'openai/gpt-oss-120b'"]
    RT["realtime_service : RealtimeGroqService\ntavily_client = TavilyClient"]
    VIS["vision_service : VisionService\n_groq_clients = 3 Groq instances\nmodel = 'qwen/qwen3.8-27b'"]
    LOC["local_llm_service : LocalLlmService\nis_loaded = False\nmodel_path = None"]

    VEC["vector_store_service : VectorStoreService\ncache_sig = matched MD5"]
    ONNX["embeddings : OnnxEmbeddings\nmodel_dir = 'models/embed-model'\noutput_dim = 384"]
    TTS["tts_service : TTS_Service\ndefault_voice = 'af_bella'\nspeed = 1.2, sample_rate = 24000"]

    TM["task_manager : TaskManager\n_pool = 4 workers"]
    TE1["task_a1b2 : TaskEntry\ntask_id = 'a1b2c3d4'\nstatus = 'running'\ntask_type = 'generate image'"]

    CS --> SESS
    SESS --> M1
    SESS --> M2
    CS --> BRAIN
    CS --> GROQ
    CS --> RT
    CS --> VIS
    CS --> LOC
    CS --> TM
    GROQ --> VEC
    RT --> VEC
    VEC --> ONNX
    TM --> TE1
```

*Figure 4.2: Object Diagram Snapshot of Runtime Singletons and Active Session State*

---

### 4.2 Dynamic Model

#### 4.2.1 Scenario (Project Interaction Sequence)

Consider the canonical unified execution scenario on `POST /chat/dex/stream` with `tts=True` (handling both instant tasks and streamed conversational output, or delegating heavy background tasks):

1. The user submits a query (via keyboard, chip click, or Web Speech transcript) in `frontend/script.js`. If `settings.thinkingSounds` and `ttsPlayer.enabled` are true, `PreStarterPlayer` plays a cached local cue (`starter_1..10.mp3`).
2. `script.js` invokes `fetch('/chat/dex/stream')` with JSON `{message, session_id, tts: true, imgbase64}`.
3. `app/main.py` calls `chat_service.get_or_create_session()`, opens an SSE `StreamingResponse`, and wraps `chat_service.process_dex_message_stream()` inside `_stream_generator()`.
4. `ChatService` appends the user message and an empty assistant placeholder to `self.sessions[session_id]`, emits `query_detected`, and invokes `BrainService.classify_primary()` (Stage 1) using `brain_idx = 0`.
5. Depending on the Stage 1 classification (`general`, `realtime`, `camera`, `task`, or `mixed`):
   - **If `task` or `mixed`:** `BrainService.classify_task()` (Stage 2) extracts structured intents and payloads (`extract_task_payloads()`), partitioning them into `INSTANT_INTENTS` and `HEAVY_INTENTS`. Instant intents execute concurrently in `TaskExecutor` (`ThreadPoolExecutor`) and emit `_actions` (`wopens`, `plays`, `apps`, `system_actions`, `cam`). Heavy intents (`generate image`, `content`) are queued in `TaskManager.submit()` and emit `_background_tasks` cards for `viewer.html` polling.
   - **If `general`, `realtime`, or `mixed`:** The system routes either to `LocalLlmService` (if `active_mode == 'offline'`), `RealtimeGroqService` (which optimizes the search query, calls `TavilyClient.search`, emits `_search_results`, and embeds web + FAISS context), or `GroqService` (which retrieves top-10 FAISS chunks via `OnnxEmbeddings`).
6. As LLM tokens arrive, `ChatService` updates `sessions[session_id][-1].content`, flushes JSON to disk every 5 chunks, and yields chunks to `_stream_generator()`.
7. When `tts_enabled=True`, `_stream_generator` buffers streamed text into complete sentences (`_split_sentences`, `_merge_short`) and submits each sentence to `_tts_pool` (`tts_service.synthesize()` via Kokoro-ONNX). Completed WAV audio payloads are base64-encoded and yielded inline as `{"audio": b64, "sentence": sent}` SSE frames.
8. `TTSPlayer` enqueues received audio segments, drives `OrbRenderer.setActive(true)`, and plays audio sequentially while supporting immediate voice interruption if the user speaks.

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant UI as script.js + OrbRenderer
    participant API as FastAPI _stream_generator
    participant Chat as ChatService
    participant Brain as BrainService
    participant Exec as TaskExecutor / TaskManager
    participant LLM as Groq / Realtime / LocalLLM
    participant Vec as VectorStore (FAISS+ONNX)
    participant TTS as TTS_Service (_tts_pool)

    User->>UI: Enter text or speak query
    UI->>UI: PreStarterPlayer.play() (if TTS enabled)
    UI->>API: POST /chat/dex/stream (message, session_id, tts, imgbase64)
    API->>Chat: get_or_create_session(session_id)
    API->>Chat: process_dex_message_stream()
    Chat-->>API: _activity: query_detected
    API-->>UI: SSE data: {session_id, activity}

    Chat->>Brain: classify_primary(msg, history[0..6])
    Brain-->>Chat: (category, method, elapsed_ms)
    Chat-->>API: _activity: decision

    alt category in (task, mixed)
        Chat->>Brain: classify_task() & extract_task_payloads()
        Brain-->>Chat: instant_intents, heavy_intents
        opt instant_intents present
            Chat->>Exec: task_executor.execute(instant_intents)
            Exec-->>Chat: TaskResponse
            Chat-->>API: _actions (wopens, apps, system, cam)
            API-->>UI: SSE data: {actions}
        end
        opt heavy_intents present
            Chat->>Exec: task_manager.submit(heavy_intents)
            Exec-->>Chat: task_ids
            Chat-->>API: _background_tasks
        end
    end

    opt category in (general, realtime, mixed)
        opt realtime (online)
            Chat->>LLM: stream_response() -> _extract_search_query() + Tavily
            LLM-->>Chat: _search_results payload
            Chat-->>API: SSE data: {search_results}
        end
        LLM->>Vec: get_retriever(k=10) / similarity_search(k=3)
        Vec-->>LLM: Top-k personal RAG chunks
        loop Token Streaming
            LLM-->>Chat: text chunk
            Chat->>Chat: save_chat_session() every 5 chunks
            Chat-->>API: text chunk
            API-->>UI: SSE data: {chunk}
            opt tts_enabled & sentence boundary reached
                API->>TTS: _tts_pool.submit(synthesize, sentence)
                TTS-->>API: 24 kHz audio bytes
                API-->>UI: SSE data: {audio: base64, sentence}
                UI->>UI: TTSPlayer.enqueue() & Orb.setActive(true)
            end
        end
    end

    Chat->>Chat: save_chat_session() final flush
    API-->>UI: SSE data: {chunk: "", done: true, session_id}
```

*Figure 4.3: Sequence Diagram for Unified Multimodal Request (`POST /chat/dex/stream`)*

#### 4.2.2 Event Flow Diagram (EFD)

The Event Flow Diagram (Figure 4.4) captures the exact asynchronous SSE event taxonomy dispatched by `ChatService`, `RealtimeGroqService`, `GroqService`, and `_stream_generator` to drive `ACTIVITY_STEPS` (`15` event keys) and UI panels in `frontend/script.js`.

```mermaid
flowchart TD
    EV0(["HTTP Request Received:\nPOST /chat/dex/stream"]) --> EV1["SSE: session_id initialized\n(done: false)"]
    EV1 --> EV2["SSE activity: query_detected"]
    EV2 --> B_CHK{"CAMERA_BYPASS_TOKEN\n+ imgbase64?"}

    B_CHK -->|Yes| EV_CAM_D["SSE activity: decision (camera, 0 ms)"] --> EV_CAM_R["SSE activity: routing (vision)\n-> vision_analyzing -> streaming_started"]
    EV_CAM_R --> EV_TXT

    B_CHK -->|No| EV_DEC["SSE activity: decision\n(general | realtime | camera | task | mixed)"]
    EV_DEC --> ROUTE_SW{"Primary Category"}

    ROUTE_SW -->|camera| EV_C1["SSE activity: routing (camera)"]
    EV_C1 --> HAS_IMG{"imgbase64 attached?"}
    HAS_IMG -->|Yes| EV_C2["SSE activity: vision_analyzing\n-> streaming_started"] --> EV_TXT
    HAS_IMG -->|No| EV_C3["SSE actions: cam.open_and_capture\n+ activity: actions_emitted"] --> EV_TXT

    ROUTE_SW -->|task / mixed| EV_T1["SSE activity: routing (task | mixed)\n-> intent_classified"]
    EV_T1 --> EV_T2["SSE activity: tasks_executing\n-> tasks_completed -> actions_emitted"]
    EV_T2 --> EV_ACT["SSE: actions payload\n(wopens, plays, apps, system, cam)"]
    EV_ACT --> EV_BG["SSE activity: background_dispatched\n+ SSE: background_tasks payload"]
    EV_BG --> MIX_CHK{"Is mixed?"}
    MIX_CHK -->|No| EV_TXT
    MIX_CHK -->|Yes| EV_RT_CHK

    ROUTE_SW -->|general / realtime| EV_RT_CHK{"Realtime Online Mode?"}
    EV_RT_CHK -->|Yes| EV_S1["SSE activity: extracting_query\n-> searching_web -> search_completed"]
    EV_S1 --> EV_S2["SSE: search_results payload\n+ context_retrieved"]
    EV_RT_CHK -->|No| EV_G1["SSE activity: context_retrieved\n-> streaming_started"]
    EV_S2 --> EV_STR["SSE activity: streaming_started\n-> first_chunk (elapsed_ms)"]
    EV_G1 --> EV_STR
    EV_STR --> EV_TXT["SSE: chunk (text tokens)"]

    EV_TXT --> TTS_CHK{"tts_enabled &\nsentence complete?"}
    TTS_CHK -->|Yes| EV_AUD["SSE: audio (base64 WAV) + sentence"]
    TTS_CHK -->|No| EV_DONE
    EV_AUD --> EV_DONE["SSE: done = true, session_id"]
```

*Figure 4.4: Event Flow Diagram (EFD) for Real-Time SSE Activity and Audio Dispatch*

#### 4.2.3 State Diagram (SD) for Each Applicable Class

Three classes in D.E.X exhibit non-trivial stateful lifecycles: `TaskEntry` (`app/services/task_manager.py`), `ChatService` (`app/services/chat_service.py`), and the Frontend Interaction Controller (`frontend/script.js`).

```mermaid
stateDiagram-v2
    [*] --> Running : TaskManager.submit() creates TaskEntry (uuid8)
    Running --> Completed : _run() finishes generation (status = completed)
    Running --> Failed : Exception or empty result (status = failed)
    Completed --> Expired : cleanup_old() after TASK_TTL (3600s)
    Failed --> Expired : cleanup_old() after TASK_TTL (3600s)
    Expired --> [*] : Removed from _tasks dict
```

*Figure 4.5: State Diagram for `TaskEntry` (Background Asynchronous Job Lifecycle)*

```mermaid
stateDiagram-v2
    [*] --> Uninitialized : Server cold boot
    Uninitialized --> OnlineMode : lifespan() creates ChatService (default online)
    Uninitialized --> OfflineMode : lifespan() creates ChatService (offline + GGUF loaded)

    OnlineMode --> OfflineMode : set_mode('offline') when GGUF available
    OfflineMode --> OnlineMode : set_mode('online')
    OnlineMode --> OnlineMode : set_mode('offline') rejected (GGUF not loaded)

    state SessionLifecycle {
        [*] --> NotLoaded
        NotLoaded --> InMemoryActive : get_or_create_session(None) creates UUID4
        NotLoaded --> InMemoryActive : load_session_from_disk() loads JSON
        InMemoryActive --> PersistedOnDisk : save_chat_session() every 5 chunks or turn end
        PersistedOnDisk --> InMemoryActive : Subsequent request in session
    }
```

*Figure 4.6: State Diagram for `ChatService` Session Persistence and Execution Mode*

```mermaid
stateDiagram-v2
    [*] --> Idle : DOMContentLoaded init()
    Idle --> Listening : micBtn click or auto-restart listening
    Listening --> Streaming : Speech isFinal or sendBtn click or Enter
    Idle --> Streaming : sendMessage() or sendMessageWithImage()

    Streaming --> Idle : stopAnswering() aborts stream
    Streaming --> SpeakingTTS : SSE audio frames enqueue into TTSPlayer
    Streaming --> Idle : SSE done=true with TTS disabled

    SpeakingTTS --> Listening : Speech detected with voiceInterrupt enabled
    SpeakingTTS --> Listening : Queue empty with autoListenMode enabled
    SpeakingTTS --> Idle : Queue empty with autoListenMode disabled

    state CameraOverlay {
        [*] --> CamClosed
        CamClosed --> CamLive : startCamera() or open_and_capture
        CamLive --> CamMinimized : Minimize click or header dblclick
        CamMinimized --> CamLive : Body click
        CamLive --> CamClosed : stopCamera() or newChat()
    }
```

*Figure 4.7: State Diagram for Frontend Client Interaction, Voice, and Camera Controller*

---

### 4.3 Functional Model

#### 4.3.1 Identification of Input/Output Values

| Data Item | Direction | Format / Type | Constraints & Validation | Source / Sink |
|---|---|---|---|---|
| `ChatRequest.message` | Input | UTF-8 `str` | `1 <= len <= 32,000` characters | User UI / `test.py` $\rightarrow$ FastAPI |
| `ChatRequest.session_id` | Input / Output | UUID4 or custom `str` | `<= 255` chars; no `..`, `/`, `\`, `\0` | Client $\leftrightarrow$ `ChatService` |
| `ChatRequest.imgbase64` | Input | Base64 JPEG/PNG/WEBP | Decoded size $\le 5,000,000$ bytes | Browser `cam-canvas` $\rightarrow$ `VisionService` |
| `ChatRequest.tts` / `ModeUpdateRequest.mode` | Input | `bool` / `str` | `mode` $\in \{\text{"online"}, \text{"offline"}\}$ | UI Toggles $\rightarrow$ `ChatService` |
| `learning_data/*.txt` & `chats_data/*.json` | Input (Internal) | UTF-8 Text & JSON | Split into `1000`-char chunks (`200` overlap) | Disk $\rightarrow$ `VectorStoreService` |
| `SSE Event Stream` | Output | `text/event-stream` JSON lines | Keys: `session_id`, `activity`, `search_results`, `actions`, `background_tasks`, `chunk`, `audio`, `done`, `error` | `_stream_generator` $\rightarrow$ `script.js` |
| `Kokoro WAV Audio` | Output | Binary `audio/wav` (or base64) | `24,000 Hz` sample rate; speed `TTS_SPEED` | `TTS_Service` $\rightarrow$ `TTSPlayer` / `/tts` |
| `Pollinations Image` | Output | Binary `image/png` | `1024x1024` Flux model; up to 3 HTTP retries | Pollinations.ai $\rightarrow$ `TaskManager` $\rightarrow$ `/tasks/{id}/image` |
| `Win32 OS & Web Actions` | Output | `os.startfile`, `ctypes`, URLs | Validated `http`/`https` URLs or `APP_MAP` executables | `TaskExecutor` $\rightarrow$ Windows OS / Browser |

*Table 4.5: Primary System Input and Output Value Specifications*

#### 4.3.2 Data Flow Diagrams (DFD)

##### Level 0 DFD (Context Diagram)

```mermaid
flowchart LR
    USER(["End User\n(Text, Voice, Webcam)"])
    GROQ(["Groq Cloud API\n(LLMs & Vision)"])
    TAVILY(["Tavily Search API\n(Live Web)"])
    POLL(["Pollinations.ai\n(Flux Image Gen)"])
    WIN32(["Windows OS\n(Apps, Media, Screen)"])

    DEX(("0.0\nD.E.X Hybrid\nAI Assistant\nSystem"))

    USER -->|"Prompts, Voice Transcript,\nCamera Frames, Mode/Settings"| DEX
    DEX -->|"SSE Text, 24 kHz Audio, Activity,\nSearch Cards, Viewer Results, Orb UI"| USER

    DEX <-->|"Classification, Chat & Vision\nPrompts / Tokens"| GROQ
    DEX <-->|"Focused Search Query /\nRanked Web Snippets"| TAVILY
    DEX <-->|"Image Prompt /\n1024x1024 PNG Bytes"| POLL
    DEX -->|"App Launches, Media Keys,\nLock, Screenshot Capture"| WIN32
```

*Figure 4.8: Level 0 Data Flow Diagram (Context Diagram) of D.E.X*

##### Level 1 DFD

```mermaid
flowchart TB
    USER(["End User"])
    GROQ(["Groq Cloud API"])
    TAVILY(["Tavily API"])
    POLL(["Pollinations.ai"])
    WIN32(["Windows OS"])

    D1[("D1: Personal Learning\n& Chat Corpus\n(learning_data/*.txt,\nchats_data/*.json)")]
    D2[("D2: FAISS Index &\nMD5 Cache\n(vector_store/)")]
    D3[("D3: Media Captures\n(camera_captures/)")]
    D4[("D4: Background Task\nRegistry (_tasks)")]
    D5[("D5: Local Model Weights\n(kokoro, embed-model, llm)")]

    P1(("1.0\nSession & Mode\nManagement"))
    P2(("2.0\nTwo-Stage Brain\nClassification"))
    P3(("3.0\nRAG Vector\nIndexing & Retrieval"))
    P4(("4.0\nHybrid Chat &\nSearch Synthesis"))
    P5(("5.0\nVision & Camera\nAnalysis"))
    P6(("6.0\nInstant OS &\nAsync Task Queue"))
    P7(("7.0\nKokoro-ONNX\nTTS Streaming"))

    USER -->|"Query, Session ID, Mode, Image"| P1
    P1 <-->|"Read / Flush JSON"| D1
    P1 -->|"Message + History"| P2
    D1 -->|"Startup Docs"| P3
    D5 -->|"BGE ONNX Weights"| P3
    P3 <-->|"Build / Query Index"| D2

    P2 -->|"general / realtime / mixed"| P4
    P2 -->|"camera"| P5
    P2 -->|"task / mixed intents"| P6

    P3 -->|"Top-k Context"| P4
    D5 -->|"GGUF Weights (Offline)"| P4
    P4 <-->|"Prompts / Tokens"| GROQ
    P4 <-->|"Web Queries / Snippets"| TAVILY

    P5 -->|"Save Snapshot"| D3
    P5 <-->|"Image + Prompt"| GROQ

    P6 -->|"Instant Actions"| WIN32
    P6 <-->|"Job State & PNG Bytes"| D4
    P6 <-->|"Flux Image Request"| POLL
    P6 <-->|"Content Generation"| P4

    P4 & P5 & P6 -->|"Response Text Chunks"| P7
    D5 -->|"Kokoro ONNX + Voices"| P7
    P7 -->|"SSE Text + Base64 Audio"| USER
    P6 -->|"Action Payloads & Task IDs"| USER
```

*Figure 4.9: Level 1 Data Flow Diagram of D.E.X Subsystems*

##### Level 2 DFD (Process 2.0: Two-Stage Brain & Process 3.0/4.0: Hybrid RAG Inference)

```mermaid
flowchart TD
    IN(["User Message + History[0..6]"]) --> P21(("2.1\nCheck Camera\nBypass Token"))
    P21 -->|"Bypass Match"| CAM_OUT(["Route: Vision Direct"])
    P21 -->|"Normal Flow"| P22(("2.2\nPrimary Classifier\nclassify_primary"))

    P22 -->|"LLM Available"| P22A(("2.2a\nGroq 20B Call +\nStrip Think Tags"))
    P22 -->|"LLM Unavailable"| P22B(("2.2b\nRule-Based\nKeyword Matcher"))
    P22A & P22B --> CAT{"Category"}

    CAT -->|"task / mixed"| P23(("2.3\nTask Classifier\nclassify_task"))
    P23 -->|"Webcam Phrases"| P23A(("2.3a\nFast Webcam Rule\n(0 ms)"))
    P23 -->|"General Tasks"| P23B(("2.3b\n18 Few-Shot\nStructured Prompt"))
    P23A & P23B --> P24(("2.4\nPayload Extraction &\nInstant/Heavy Split"))
    P24 --> EXEC_OUT(["Instant -> TaskExecutor\nHeavy -> TaskManager"])

    CAT -->|"general / realtime / mixed"| P31(("3.1\nTokenize & Embed Query\n(OnnxEmbeddings 384-d)"))
    P31 --> P32(("3.2\nFAISS Top-k Search\n(k=10 Online / k=3 Offline)"))
    P32 --> P41(("4.1\nLayer System Prompt +\nTime + RAG + Tavily"))
    P41 --> MODE{"Active Mode"}
    MODE -->|"online"| P42(("4.2\nGroq Round-Robin /\nFallback Stream"))
    MODE -->|"offline"| P43(("4.3\nLocalLlmService\nGGUF Stream"))
    P42 & P43 --> REP(("4.4\nRepetition Loop\nGuard & SSE Yield"))
```

*Figure 4.10: Level 2 Data Flow Diagram for Two-Stage Brain Routing and Hybrid RAG Inference*

##### Functional Dependencies Between Processes

| Source Process | Target Process | Dependency Type & Data Passed |
|---|---|---|
| `1.0 Session & Mode` | `2.0 Two-Stage Brain` | Sequential data dependency: provides sanitized `session_id`, `user_message`, and trimmed `(user, assistant)` history |
| `3.0 RAG Vector Indexing` | `4.0 Hybrid Chat Synthesis` | Pre-startup initialization dependency: `VectorStoreService` must initialize before `GroqService`, `RealtimeGroqService`, and `LocalLlmService` |
| `2.0 Two-Stage Brain` | `4.0`, `5.0`, `6.0` | Control & routing dependency: Stage 1 category selects downstream inference/vision/task pipelines; Stage 2 populates `TaskExecutor` payloads |
| `4.0 Hybrid Chat Synthesis` | `6.0 Task Queue` | Service dependency: `TaskExecutor._do_content()` depends on `GroqService` (primary) and `LocalLlmService` (fallback) |
| `4.0`, `5.0`, `6.0` | `7.0 Kokoro TTS Streaming` | Producer-consumer stream dependency: text chunks enter sentence buffer (`_split_sentences`), driving parallel WAV synthesis when `tts=True` |

*Table 4.6: Functional Dependencies Among Level 1 DFD Processes*

#### 4.3.3 Identification of Constraints

| Constraint Category | Constraint Specification | Enforcement Mechanism |
|---|---|---|
| **Message & Audio Bounds** | Chat input: `1` to `32,000` chars; TTS input: `1` to `5,000` chars | Pydantic `Field` validation in `app/models.py` + HTML `maxlength="32000"` |
| **Session Security** | `session_id` length $\le 255$; no `\0`, `..`, `/`, or `\` | `ChatService.validate_session_id()` raising `ValueError` -> HTTP 400 |
| **Vision Payload Limit** | Base64 decoded image bytes $\le 5,000,000$ bytes | `VisionService.describe_image()` checks `len(decoded) > VISION_MAX_IMAGE_BYTES` |
| **Offline Mode Precondition** | Switching to `offline` requires an actual `.gguf` model loaded in `models/llm/` | `ChatService.set_mode("offline")` checks `local_llm_service.is_available()` |
| **Platform Constraints** | Win32 workstation lock, media virtual keys, `os.startfile`, and `taskkill` target Windows (`win32`) | Explicit `if sys.platform == "win32":` guards in `dex.py` and `task_executor.py` |
| **Execution Timeouts** | Instant tasks timeout at `30 s`; Pollinations fetch at `60 s` $\times 3$; TTS future drain at `15 s`; startup health at `60 s`; client fetch abort at `300 s` | `ThreadPoolExecutor` timeouts, `httpx` timeout, `AbortController` in `script.js` |
| **Single-User State** | In-memory `sessions` and `_tasks` dictionaries assume single-worker process execution | `uvicorn` single worker (`run.py`); multi-worker deployment would drop shared in-memory state |

*Table 4.7: Validation, Operational, and Architectural Constraints*

---

### 4.4 Database Design

#### 4.4.1 Schema Definitions

Rather than deploying an external relational database server (SQLite/PostgreSQL), D.E.X intentionally implements a **zero-configuration hybrid persistence architecture** documented in [chat_service.py](file:///d:/PROJECTS/DEX/app/services/chat_service.py#L40-L44): in-memory dictionaries paired with human-readable JSON chat documents, flat UTF-8 learning texts, a binary FAISS dense vector index, and filesystem media artifacts. Table 4.8 formalizes the schema definitions across all six storage collections.

| Store / Collection | Physical Path / Container | Attributes & Data Types | Candidate Keys (CK) | Primary Key (PK) | Logical Foreign Keys (FK) |
|---|---|---|---|---|---|
| **`CHAT_SESSION_JSON`** | `database/chats_data/chat_<safe_id>.json` (34 files observed; 128 total messages) | `session_id: str`, `messages: List[{role: str ('user'\|'assistant'), content: str}]` | `{session_id}`, `{filename}` | `session_id` | None (root conversation aggregate) |
| **`LEARNING_DOCUMENT`** | `database/learning_data/*.txt` (`system_context.txt`, `userdata.txt`, `userinterest.txt`) | `filename: str`, `content: str (UTF-8)`, `mtime: float`, `size_bytes: int` | `{filename}` | `filename` | None (ingested into `VECTOR_CHUNK.source`) |
| **`VECTOR_STORE_INDEX`** | `database/vector_store/index.faiss`, `index.pkl`, `cache_sig.txt` | `vector_id: int`, `embedding: float32[384]`, `page_content: str (<=1000 chars)`, `metadata.source: str`, `cache_sig: str (MD5 hex 32)` | `{vector_id}` | `vector_id` | `metadata.source` $\rightarrow$ `LEARNING_DOCUMENT.filename` or `chat_<safe_id>` |
| **`CAMERA_CAPTURE`** | `database/camera_captures/cam_<id16>_<ts>.jpg` & `screenshot_<ts>.png` (11 files observed) | `filename: str`, `binary_data: bytes (JPEG/PNG)`, `captured_at: str (YYYYMMDD_HHMMSS)` | `{filename}` | `filename` | Logical prefix `<id16>` $\rightarrow$ `CHAT_SESSION_JSON.session_id` (first 16 chars) |
| **`BACKGROUND_TASK`** (In-Memory) | `TaskManager._tasks` (`Dict[str, TaskEntry]`) | `task_id: str (uuid8)`, `status: str`, `task_type: str`, `label: str`, `prompt: str`, `result: dict`, `error: str`, `created_at: float`, `image_bytes: bytes` | `{task_id}` | `task_id` | Referenced via `/tasks/{task_id}` URL parameter |
| **`CLIENT_SETTINGS`** (Browser) | `localStorage['dex_settings']` | `autoOpenActivity: bool`, `autoOpenSearchResults: bool`, `thinkingSounds: bool`, `voiceInterrupt: bool` | Single client profile key | `'dex_settings'` | None |

*Table 4.8: Storage Schema Definitions Across Disk, Vector Index, In-Memory, and Client Stores*

#### 4.4.2 Normalization

Because D.E.X utilizes document-oriented JSON files, flat knowledge corpora, and a dense FAISS vector index instead of an RDBMS, classical SQL relational normalization is **not directly enforced at the storage engine level**; this is an intentional architectural choice. As documented in `app/services/chat_service.py`, storing each session as a self-contained JSON document enables sub-microsecond in-memory Python `dict` lookups, human-readable debugging, atomic single-file writes, and direct document ingestion by `VectorStoreService.load_chat_history()` without SQL join overhead.

Nevertheless, to evaluate data integrity rigorously and prepare a clean migration path for multi-user relational storage, Table 4.9 maps the existing denormalized structures against **1NF, 2NF, 3NF, and BCNF**:

| Logical Entity | Current Implementation Form | Normalization Audit | Equivalent 3NF / BCNF Relational Decomposition |
|---|---|---|---|
| **Chat Sessions & Messages** | **Unnormalized / Non-1NF:** `chat_<safe_id>.json` embeds a nested repeating array `messages[]` inside the session document | `messages` violates 1NF atomicity due to nested array storage, though `role` and `content` are atomic inside each array element | `CHAT_SESSION(session_id PK, created_at)` $\leftarrow$ 1:N $\rightarrow$ `CHAT_MESSAGE(message_id PK, session_id FK, seq_no, role, content)` — achieves **BCNF** (all determinants are superkeys) |
| **Vector Chunks & Source Metadata** | **Denormalized for Search Speed:** `index.pkl` stores duplicated `metadata.source` strings per chunk | Redundant `source` labels across multiple `1000`-char chunks from the same file; deliberately retained so FAISS `Document` returns self-contained provenance in `O(1)` | `SOURCE_DOC(source_id PK, source_type, filename, md5_sig)` $\leftarrow$ 1:N $\rightarrow$ `VECTOR_CHUNK(chunk_id PK, source_id FK, chunk_index, page_content, embedding)` — achieves **3NF** |
| **Background Tasks (`TaskEntry`)** | **2NF / 3NF Compliant:** Keyed solely by `task_id`; `label` is functionally dependent on `task_type` (`generate image` $\rightarrow$ `'Generating image'`) | `task_type -> label` represents a minor transitive dependency (`task_id -> task_type -> label`) acceptable for volatile in-memory caching | Separating `TASK_TYPE_CATALOG(task_type PK, default_label)` eliminates the transitive dependency to satisfy **3NF/BCNF** |
| **Camera Captures** | **1NF Composite Filename Key:** `cam_<id16>_<ts>.jpg` encodes truncated session prefix and timestamp inside the filename string | Truncated 16-char prefix prevents strict referential foreign-key enforcement if session IDs collide in prefix | `CAMERA_CAPTURE(capture_id PK, session_id FK, file_path, mime_type, captured_at)` — achieves **BCNF** with full FK integrity |

*Table 4.9: Normalization Mapping of D.E.X Logical Entities (1NF through 3NF/BCNF)*

#### 4.4.3 Entity-Relationship (E-R) Diagram

```mermaid
erDiagram
    CHAT_SESSION {
        string session_id PK
        string safe_filename UK
        string execution_mode
    }
    CHAT_MESSAGE {
        int seq_no PK
        string session_id FK
        string role
        string content
    }
    LEARNING_DOCUMENT {
        string filename PK
        string content
        float mtime
        int size_bytes
    }
    VECTOR_CACHE {
        string cache_sig PK
        int vector_count
    }
    VECTOR_CHUNK {
        int vector_id PK
        string source_key FK
        string page_content
        vector384 embedding
    }
    CAMERA_CAPTURE {
        string filename PK
        string session_prefix FK
        string capture_type
        string captured_at
        bytes image_data
    }
    BACKGROUND_TASK {
        string task_id PK
        string status
        string task_type
        string label
        string prompt
        json result
        string error
        float created_at
        bytes image_bytes
    }
    CLIENT_SETTINGS {
        string storage_key PK
        bool autoOpenActivity
        bool autoOpenSearchResults
        bool thinkingSounds
        bool voiceInterrupt
    }

    CHAT_SESSION ||--o{ CHAT_MESSAGE : "contains"
    CHAT_SESSION ||--o{ CAMERA_CAPTURE : "logs_visual_frame"
    CHAT_SESSION ||--o{ VECTOR_CHUNK : "indexed_into"
    LEARNING_DOCUMENT ||--o{ VECTOR_CHUNK : "chunked_into"
    VECTOR_CACHE ||--|{ VECTOR_CHUNK : "validates_md5"
    CHAT_SESSION ||--o{ BACKGROUND_TASK : "triggers"
```

*Figure 4.11: Entity-Relationship (E-R) Diagram of D.E.X Persistent and Volatile Data Stores*

---

## Chapter 5: Construction Phase

### 5.1 CASE Tools Used to Design

During the Construction and Design phases, D.E.X relied on lightweight, code-first Computer-Aided Software Engineering (CASE) tools, runtime profilers, and diagnostic utilities integrated directly into the local development workflow:

| CASE / Engineering Tool | Category | Role in D.E.X Development |
|---|---|---|
| **Visual Studio Code (`code`)** | Primary IDE & Code Editor | Python/HTML/CSS/JS authoring, `.env` management, and integrated terminal debugging (also mapped in `TaskExecutor.APP_MAP`) |
| **Python `logging` + `TeeStream` (`app/utils/logger.py`)** | Runtime Trace & Diagnostic Logger | Mirrors all `stdout`/`stderr` output to `logs.txt` alongside structured `[TIMING]`, `[BRAIN-PRIMARY]`, `[CONTEXT]`, and `[TTS]` instrumentation |
| **FastAPI `TimingMiddleware` (`app/main.py`)** | API Latency Profiler | Captures per-route HTTP method, path, response status, and execution time to sub-millisecond precision |
| **Interactive CLI Harness (`test.py`)** | API Functional Test Client | Exercises `/chat`, `/chat/realtime`, `/chat/history/{session_id}`, and cross-mode session sharing independently of the browser UI |
| **Browser Developer Tools (Chrome / Edge WebView2 DevTools)** | Frontend & WebGL Inspector | Inspects SSE `text/event-stream` payloads, DOM updates, Web Speech API transcripts, camera `canvas` captures, and WebGL shader compilation logs (`dex.py --debug`) |
| **Python `pip` & `venv` (`.lnk` / Environment)** | Dependency & Packaging Manager | Manages third-party libraries declared in `requirements.txt` |
| **External UML / Diagramming Suite** | Architecture Modeling | `[TO BE PROVIDED — specify if external offline tools such as Draw.io, Lucidchart, or StarUML were used during initial academic drafting]` |

*Table 5.1: CASE Tools, Runtime Inspectors, and Development Utilities*

---

### 5.2 Coding Languages and Operating Systems Used

D.E.X combines five programming/markup/shading languages across a multi-runtime Windows desktop and web stack:

| Technology / Language | Layer | Exact Role in D.E.X |
|---|---|---|
| **Python 3.12+ (Tested on 3.12 & 3.15.2)** | Backend, Desktop Shell, CLI | Implements FastAPI REST/SSE API (`app/main.py`), service orchestration (`app/services/`), `pywebview` launcher (`dex.py`), and `test.py` |
| **JavaScript (ES6+)** | Frontend Logic (`script.js`, `orb.js`, `viewer.html`, `splash.html`) | Manages `ReadableStream` SSE parsing, `TTSPlayer`, `PreStarterPlayer`, Web Speech API, `MediaDevices` PIP camera, `localStorage`, and WebGL rendering |
| **GLSL (OpenGL Shading Language ES 1.0)** | GPU Shader Graphics (`orb.js`) | Implements real-time vertex/fragment shaders with 3D Simplex noise (`snoise3`), YIQ hue rotation, and alpha extraction for the animated 3D orb |
| **HTML5** | UI Markup (`index.html`, `splash.html`, `viewer.html`) | Structures semantic workspace panels, glassmorphic modals, PIP camera container, and standalone task viewer |
| **CSS3** | Styling & Responsive Layout (`style.css`, inline `splash.html`/`viewer.html`) | Implements `#050510` cosmos palette, `backdrop-filter: blur(32px)` glassmorphism, keyframe animations, and `@media` breakpoints (`768px`, `480px`) |
| **FastAPI + Uvicorn (ASGI)** | Web Server Framework | Serves async endpoints, CORS/Timing middleware, static `/app` mount, and non-blocking SSE streams |
| **Pydantic** | Schema Validation | Enforces field bounds and JSON serialization in `app/models.py` |
| **PyWebView (Edge WebView2 on Windows)** | Native Desktop Wrapper | Wraps splash screen and web UI inside a native desktop window with dynamic `.ico` generation and lifecycle cleanup |
| **LangChain (`langchain-groq`, `langchain-community`, `langchain-text-splitters`, `langchain-huggingface`)** | AI Orchestration & RAG Glue | Builds `ChatPromptTemplate`, `RecursiveCharacterTextSplitter`, FAISS wrappers, and `ChatGroq` clients |
| **ONNX Runtime + Rust `tokenizers` + `faiss-cpu` + `numpy`** | Edge Vector Search | Executes `BAAI/bge-small-en-v1.5` (`model.onnx`) mean-pooled L2-normalized embeddings and local FAISS similarity retrieval |
| **`kokoro-onnx` + `soundfile`** | Local Neural Speech | Synthesizes 24 kHz WAV speech buffers locally from `kokoro.onnx` and `voices.bin` |
| **`llama-cpp-python`** | Local Offline LLM Engine | Loads and streams quantized `.gguf` weights in `models/llm/` with GPU offloading |
| **Groq SDK, Tavily (`tavily-python`), `httpx`, `Pillow`** | Cloud AI, Search & Imaging | Vision VLM (`qwen/qwen3.8-27b`), Tavily web search, Pollinations Flux download, and `ImageGrab` desktop screenshots |
| **Microsoft Windows 10 / 11 (64-bit, Win32)** | Target Operating System | Hosts backend/desktop runtimes; provides `ctypes.windll.user32` (workstation lock, media virtual keys), `shell32` (`AppUserModelID`), `os.startfile`, and `taskkill` |

*Table 5.2: Programming Languages, Frameworks, and Operating Systems*

---

### 5.3 Database Connectivity Procedure

Because D.E.X employs a hybrid filesystem, JSON, and FAISS persistence layer rather than an external SQL server, "database connectivity" encompasses environment binding, local directory provisioning, vector store index connection/validation, and thread-safe session persistence:

1. **Environment & Path Initialization (`config.py`):**  
   On import, `config.py` resolves `BASE_DIR = Path(__file__).parent`, invokes `load_dotenv(BASE_DIR / ".env")`, and ensures all required data directories exist via `.mkdir(parents=True, exist_ok=True)` for `LEARNING_DATA_DIR`, `CHATS_DATA_DIR`, `VECTOR_STORE_DIR`, `CAMERA_CAPTURES_DIR`, `LOCAL_LLM_DIR`, and `EMBEDDING_MODEL_PATH`. Table 5.3 summarizes the runtime configuration variables loaded from `.env` and `config.py`.

| Variable | Configured Value / Default | Purpose |
|---|---|---|
| `GROQ_API_KEY`, `_2`, `_3` | 3 keys set in `.env` (secrets masked) | Primary and fallback Groq authentication pool |
| `TAVILY_API_KEY` | Set in `.env` (masked) | Authenticates `TavilyClient` for live web search |
| `GROQ_MODEL` | `openai/gpt-oss-120b` | Main online conversational LLM |
| `GROQ_BRAIN_MODEL` / `INTENT_CLASSIFY_MODEL` | `openai/gpt-oss-20b` | Stage 1 & Stage 2 cognitive classification models |
| `GROQ_VISION_MODEL` | `qwen/qwen3.8-27b` (`.env`), fallback `qwen/qwen3.6-27b` (`config.py`) | Multimodal webcam frame analyzer |
| `EMBEDDING_MODEL` / `EMBEDDING_MODEL_DIR` | `BAAI/bge-small-en-v1.5` / `./models/embed-model` | Dense embedding model directory for RAG |
| `DEX_MODE_DEFAULT` | `online` (default in `config.py`) | Initial execution mode at startup |
| `LOCAL_LLM_N_GPU_LAYERS` / `LOCAL_LLM_N_CTX` | `-1` (all layers) / `4096` | `llama-cpp-python` hardware and context tuning |
| `KOKORO_VOICE` / `TTS_RATE` / `TTS_SPEED` | `"af_bella"` / `+20%` (`1.2`) | Kokoro-ONNX voice preset and speed multiplier |
| `ASSISTANT_NAME` / `DEX_USER_TITLE` | `Dex` / `Sir` | Persona identity and user salutation |

*Table 5.3: Configuration Variables Defined in `.env` and `config.py`*

2. **FAISS Vector Store Connection & MD5 Cache Validation (`VectorStoreService`):**  
   Inside FastAPI's `lifespan` startup hook (`app/main.py` lines 178–181), `VectorStoreService()` selects `OnnxEmbeddings` if `models/embed-model/model.onnx` exists (otherwise falling back to `HuggingFaceEmbeddings`). Next, `create_vector_store()` computes an MD5 digest (`_compute_data_signature()`) over every `*.txt` file in `database/learning_data/` and every `*.json` file in `database/chats_data/` using `"{filename}:{st_mtime}:{st_size}"`.
   - *Cache Hit:* If `index.faiss` and `cache_sig.txt` exist and match the computed MD5 hash, `FAISS.load_local(str(VECTOR_STORE_DIR), self.embeddings, allow_dangerous_deserialization=True)` mounts the pre-built index into memory immediately.
   - *Cache Miss / Rebuild:* If any source file changed or was added, `load_learning_data()` and `load_chat_history()` ingest all documents, split them with `RecursiveCharacterTextSplitter(1000, 200)`, embed batches via `OnnxEmbeddings`, build a fresh `FAISS` index, and persist `index.faiss`, `index.pkl`, and `cache_sig.txt` to disk.

3. **Thread-Safe JSON Session Connection (`ChatService`):**  
   When an API call supplies `session_id`, `ChatService.get_or_create_session()` validates the ID, checks `self.sessions` in RAM, and otherwise calls `load_session_from_disk()` to deserialize `database/chats_data/chat_<safe_id>.json` into `List[ChatMessage]`. Writes occur via `save_chat_session()` under `self._save_lock` (`threading.Lock()`) with 3 retry attempts every 5 streamed chunks, on turn completion, and during server shutdown.

4. **Client Browser State Connectivity (`localStorage`):**  
   User interface preferences (`autoOpenActivity`, `autoOpenSearchResults`, `thinkingSounds`, `voiceInterrupt`) are persisted synchronously in `window.localStorage` under the key `'dex_settings'`.

---

### 5.4 Code Description

#### Project Directory Structure

```text
DEX/
├── dex.py                         # Native PyWebView desktop launcher & splash lifecycle
├── run.py                         # Uvicorn ASGI runner, startup validation & audio pre-gen
├── config.py                      # Path bootstrapping, .env parsing & system prompts
├── test.py                        # Interactive CLI test client for /chat & /chat/realtime
├── requirements.txt               # Python dependency manifest
├── changes.txt                    # Prototype evolution log (GlaDOS -> DEX) & roadmap
├── readme.md                      # Technical overview, setup & API reference
├── .env                           # Local environment secrets & model parameters
├── logs.txt                       # Mirrored stdout/stderr runtime log via TeeStream
├── app/
│   ├── main.py                    # FastAPI routes, lifespan, TimingMiddleware, SSE + TTS pool
│   ├── models.py                  # Pydantic DTOs (ChatRequest, ChatResponse, ModeResponse, etc.)
│   ├── generate_thinking_audio.py # Kokoro-ONNX starter_1..10.mp3 pre-generator
│   ├── services/
│   │   ├── brain_service.py       # Two-stage cognitive router & few-shot task extractor
│   │   ├── chat_service.py        # Session persistence, mode toggle & unified stream router
│   │   ├── decision_types.py      # Category/intent constants & instant/heavy partitions
│   │   ├── groq_service.py        # Cloud LLM client, key failover, RAG prompt builder
│   │   ├── realtime_service.py    # Query optimizer + Tavily web search subclass
│   │   ├── local_llm_service.py   # Offline GGUF runner via llama-cpp-python
│   │   ├── onnx_embed_service.py  # PyTorch-free ONNX + Tokenizers BGE embedding provider
│   │   ├── vector_store.py        # FAISS index builder, MD5 cache & retriever factory
│   │   ├── vision_service.py      # Multimodal base64 image analyzer (Groq vision)
│   │   ├── task_executor.py       # Win32 automation, URL/search builders, Pollinations, content
│   │   ├── task_manager.py        # 4-worker ThreadPoolExecutor background job manager
│   │   └── tts_service.py         # Pre-warmed Kokoro-ONNX 24 kHz WAV synthesizer
│   └── utils/
│       ├── key_rotation.py        # Brain/Chat API key index pair selector
│       ├── logger.py              # TeeStream dual console + logs.txt writer
│       ├── retry.py               # Retry wrapper for blocking API calls
│       └── time_info.py           # Formatted current date/time string helper
├── frontend/
│   ├── index.html                 # Main glassmorphic assistant workspace
│   ├── splash.html                # 520x380 WebGL orb desktop splash loader
│   ├── viewer.html                # Asynchronous image/content result viewer & editor
│   ├── style.css                  # Deep-cosmos CSS variables, glass panels & animations
│   ├── script.js                  # SSE reader, Web Speech, PIP camera, TTSPlayer
│   ├── orb.js                     # WebGL GLSL 3D Simplex noise OrbRenderer
│   ├── audio/                     # starter_1.mp3 .. starter_10.mp3 cues
│   └── img/                       # logo.ico & logo.png desktop/app branding
├── models/
│   ├── embed-model/               # BAAI/bge-small-en-v1.5 ONNX weights & tokenizer.json
│   ├── kokoro/                    # kokoro.onnx (325.5 MB) & voices.bin (28.2 MB)
│   └── llm/                       # User-supplied .gguf models for Offline Mode
└── database/
    ├── learning_data/             # system_context.txt, userdata.txt, userinterest.txt
    ├── chats_data/                # Persistent session JSON files (chat_<id>.json)
    ├── vector_store/              # index.faiss, index.pkl, cache_sig.txt
    └── camera_captures/           # Captured webcam JPEGs & desktop screenshots
```

#### Core Modules and Components

- **Cognitive Routing (`brain_service.py`, `decision_types.py`):** Implements the two-stage decision pipeline separating intent triage (`general`, `realtime`, `camera`, `task`, `mixed`) from structured multi-task decomposition and payload normalization.
- **Orchestration & Modes (`chat_service.py`):** Coordinates session lifecycles, `online`/`offline` execution switching, camera auto-capture loops, instant vs. background task splitting, and chunk-level disk persistence.
- **Inference & Search (`groq_service.py`, `realtime_service.py`, `local_llm_service.py`, `vision_service.py`):** Encapsulate Groq cloud streaming with failover, Tavily query refinement and search synthesis, local GGUF inference, and base64 multimodal vision analysis.
- **Memory & Speech (`vector_store.py`, `onnx_embed_service.py`, `tts_service.py`):** Power local semantic retrieval (`BAAI/bge-small-en-v1.5` ONNX + FAISS) and pre-warmed neural speech output (`Kokoro-ONNX`).
- **Execution & Presentation (`task_executor.py`, `task_manager.py`, `main.py`, `dex.py`, `frontend/*`):** Execute parallel Win32/web actions, queue heavy async jobs, stream SSE + audio frames concurrently, and render the WebGL/glassmorphic UI.

#### Important Algorithms

**Algorithm 1: Two-Stage Contextual Intent Routing (`BrainService.classify`)**  
1. Format the trailing `MAX_CONTEXT_TURNS = 6` `(user, assistant)` pairs (each truncated to `600` chars) and append a correction hint if `user_message` contains correction phrases (`"i meant"`, `"not that"`, `"try again"`, etc.).
2. Invoke `classify_primary` (temperature `0.0`, `INTENT_CLASSIFY_MODEL`), strip any `<think>...</think>` blocks, and match one of `ALL_CATEGORIES`. On failure, fall back to `_rule_based_primary()`.
3. If `category` is `"task"` (or `"mixed"` in `ChatService`), execute Stage 2 (`classify_task`):
   - Check deterministic `rule-fast` webcam open/close triggers (`0 ms`).
   - Otherwise invoke `_run_llm_structured` prepended with `18` few-shot `(HumanMessage, AIMessage)` exemplars to emit comma-separated `task_type clean_query` directives.
   - Parse into `(task_type, clean_query)` tuples via `_parse_task_decisions`, then partition intents into `INSTANT_INTENTS` (`ThreadPoolExecutor` max 6 workers) vs. `HEAVY_INTENTS` (`TaskManager` 4-worker async queue).

**Algorithm 2: Mean-Pooled L2-Normalized ONNX Embedding (`OnnxEmbeddings._embed_batch`)**  
Given a batch of $B$ texts:
1. Encode batch with Rust `Tokenizer` (`max_length = 512`, `[PAD]` ID `0`), producing tensors `input_ids`, `attention_mask`, and `token_type_ids` of shape $(B, L)$.
2. Run `ort.InferenceSession` (`ORT_ENABLE_ALL`, 4 CPU threads) to obtain token hidden states $\mathbf{H} \in \mathbb{R}^{B \times L \times 384}$.
3. Compute attention-masked mean pooling and L2 normalization:

$$\mathbf{e}_i = \frac{\sum_{t=1}^{L} m_{i,t} \mathbf{H}_{i,t}}{\max\left(\sum_{t=1}^{L} m_{i,t},\, 10^{-9}\right)}, \qquad \hat{\mathbf{e}}_i = \frac{\mathbf{e}_i}{\max\left(\|\mathbf{e}_i\|_2,\, 10^{-12}\right)}$$

**Algorithm 3: Sentence-Buffered Parallel Inline TTS Streaming (`_stream_generator` in `app/main.py`)**  
To minimize perceived speech latency without choppy word-by-word synthesis, `_stream_generator` runs a lookahead sentence pipeline backed by `_tts_pool = ThreadPoolExecutor(max_workers=4)` (Figure 5.1):
1. Accumulate incoming text `chunk` into `buffer`.
2. Split complete clauses at punctuation boundaries `(?<=[.!?,;:])\s+` via `_split_sentences`, enforcing `_MIN_WORDS_FIRST = 2` for the first sentence and `_MIN_WORDS = 3` for subsequent sentences, then merge tiny trailing fragments ($\le 2$ words) via `_merge_short`.
3. Hold the newest complete sentence (`held`) for one iteration so short fragments from the next split can merge cleanly; submit prior `held` sentences to `_tts_pool.submit(_generate_tts_sync, text)`—or flush early if `buffer` has $\ge 4$ words and exceeds `_TTS_BUFFER_TIMEOUT = 2.0 s`.
4. Drain completed futures in FIFO order (`audio_queue[0][0].done()`), base64-encode WAV bytes, and emit `{"audio": b64, "sentence": sent}` SSE frames interleaved with streamed text chunks.

```mermaid
flowchart LR
    TOK["LLM Token Chunks"] --> BUF["Text Buffer"]
    BUF --> SPLIT["_split_sentences() + _merge_short()\n(Min 2/3 words, merge <=2 words)"]
    SPLIT --> HOLD["1-Sentence Lookahead Hold\n(or 2.0s Timeout Flush >=4 words)"]
    HOLD --> POOL["_tts_pool.submit()\n(4 ThreadPool Workers -> Kokoro-ONNX 24 kHz)"]
    POOL --> DRAIN["FIFO Future Drain\n-> Base64 Audio SSE Frame"]
    DRAIN --> PLAY["Client TTSPlayer Queue\n+ OrbRenderer.setActive(true)"]
```

*Figure 5.1: Kokoro-ONNX Sentence-Buffered Parallel Inline TTS Execution Pipeline*

**Algorithm 4: Procedural 3D Simplex Noise Orb Shader (`OrbRenderer` in `frontend/orb.js`)**  
For every pixel fragment in normalized coordinates $\mathbf{u} \in [-1, 1]^2$, the WebGL fragment shader rotates $\mathbf{u}$ by accumulated `rot`, applies sinusoidal hover distortion modulated by `hover * hoverIntensity`, samples 3D Simplex noise $n_0 = 0.5 \cdot \text{snoise3}(\mathbf{u} \cdot 0.65,\, 0.5 t) + 0.5$ to perturb the radial boundary $r_0$, evaluates inverse-distance (`v0`) and orbiting inverse-square (`v1`) light fields over YIQ hue-shifted purple/cyan/indigo palette colors, and outputs premultiplied alpha via `extractAlpha()`.

#### Implementation Workflow

1. **Desktop Launch (`dex.py`):** Sets Windows `AppUserModelID`, locates/generates `.ico`, spawns `python run.py`, opens `520x380` `splash.html`, polls `GET /health` every `200 ms`, animates progress up to `88%` asymptotically ($90 \cdot (1 - 2^{-t/6})$), plays `startExitAnimation()` at `100%`, resizes to `1280x800`, and loads `http://127.0.0.1:8000`.
2. **Backend Boot (`run.py` + `app/main.py`):** Resets `logs.txt`, validates API keys and directories, invokes `app.generate_thinking_audio` if needed, starts Uvicorn on `0.0.0.0:8000`, and runs `lifespan()` to initialize all 9 singleton services in dependency order.
3. **Request Execution:** User interactions flow through `POST /chat/dex/stream` $\rightarrow$ `ChatService.process_dex_message_stream()` $\rightarrow$ SSE `_stream_generator()` $\rightarrow$ `script.js` DOM/audio/action handlers.

#### Relevant Source Code Excerpts with Explanations

**Excerpt 1 — ONNX Mean Pooling & L2 Normalization (`app/services/onnx_embed_service.py`, lines 50–76):**  
Demonstrates how D.E.X executes Transformer embeddings directly in NumPy and ONNX Runtime without loading PyTorch:

```python
    def _embed_batch(self, batch_texts: List[str]) -> np.ndarray:
        """Run tokenization, ONNX inference, mean pooling, and L2 normalization."""
        encoded = self.tokenizer.encode_batch(batch_texts)
        input_ids = np.array([e.ids for e in encoded], dtype=np.int64)
        attention_mask = np.array([e.attention_mask for e in encoded], dtype=np.int64)
        token_type_ids = np.array([e.type_ids for e in encoded], dtype=np.int64)

        outputs = self.session.run(None, {
            "input_ids": input_ids,
            "attention_mask": attention_mask,
            "token_type_ids": token_type_ids,
        })
        last_hidden_state = outputs[0]  # Shape: (batch_size, seq_len, 384)

        input_mask_expanded = np.expand_dims(attention_mask, -1).astype(float)
        sum_embeddings = np.sum(last_hidden_state * input_mask_expanded, axis=1)
        sum_mask = np.clip(input_mask_expanded.sum(axis=1), a_min=1e-9, a_max=None)
        embeddings = sum_embeddings / sum_mask

        norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
        embeddings = embeddings / np.clip(norms, a_min=1e-12, a_max=None)
        return embeddings
```

**Excerpt 2 — Crash-Resilient Thread-Locked Session Persistence (`app/services/chat_service.py`, lines 713–746):**  
Shows how active sessions serialize deterministically to disk with retry protection against transient Windows file-lock collisions:

```python
        safe_session_id = session_id.replace("-", "").replace(" ", "_")
        filepath = CHATS_DATA_DIR / f"chat_{safe_session_id}.json"
        chat_dict = {
            "session_id": session_id,
            "messages": [{"role": msg.role, "content": msg.content} for msg in messages]
        }
        for attempt in range(3):
            try:
                with self._save_lock:
                    with open(filepath, "w", encoding="utf-8") as f:
                        json.dump(chat_dict, f, indent=2, ensure_ascii=False)
                return
            except OSError as e:
                if attempt < 2:
                    time.sleep(0.1 * (attempt + 1))
```

**Excerpt 3 — Two-Stage Routing Entrypoint (`app/services/brain_service.py`, lines 280–293):**  
Shows Stage 1 classification gating Stage 2 task decomposition only when `category == "task"` (or `"mixed"` in `ChatService`):

```python
    def classify(
        self,
        user_message: str,
        chat_history: Optional[List[Tuple[str, str]]] = None,
        key_index: int = 0,
    ) -> Tuple[str, List[str], str, int]:
        category, method1, ms1 = self.classify_primary(user_message, chat_history, key_index)
        if category == "task":
            task_types, method2, ms2 = self.classify_task(user_message, chat_history, key_index)
            return (category, task_types, f"{method1}+{method2}", ms1 + ms2)
        return (category, [], method1, ms1)
```

---

### 5.5 Input/Output Interface

#### User Interface Description

The frontend (`frontend/index.html`, `style.css`, `splash.html`, `viewer.html`) implements a dark glassmorphic single-page workspace grounded in CSS custom properties: deep cosmos canvas (`#050510`), frosted translucent glass panels (`rgba(10, 10, 28, 0.72)` with `backdrop-filter: blur(32px) saturate(1.2)`), electric violet primary accent (`#7c6aef`), teal-cyan secondary accent (`#4ecdc4`), and `Poppins` typography. Responsive breakpoints at `768px` and `480px` adapt the header, PIP camera dimensions, and input bar cleanly across desktop and mobile viewports.

#### Input Mechanisms & Output Mechanisms

| Modality | Input Mechanism | Output Mechanism | Implementation Location |
|---|---|---|---|
| **Text Chat** | Auto-resizing `<textarea>` (max 32,000 chars, live counter after 100 chars), `Enter` submit / `Shift+Enter` newline, 4 Welcome prompt chips | Streaming message bubbles with animated `|` cursor, stop-generation button (`AbortController`), and dynamic time-of-day greeting | [index.html](file:///d:/PROJECTS/DEX/frontend/index.html), [script.js](file:///d:/PROJECTS/DEX/frontend/script.js) |
| **Voice Interaction** | Browser Web Speech API (`SpeechRecognition` / `webkitSpeechRecognition`) with continuous `autoListenMode`, 500 ms final debounce, and live `speech-widget` transcript | `PreStarterPlayer` instant thinking cues (`starter_1..10.mp3`), sequential `TTSPlayer` 24 kHz audio playback, and instant speech barge-in (`voiceInterrupt`) | [script.js](file:///d:/PROJECTS/DEX/frontend/script.js#L75-L421) |
| **Vision & Camera** | `MediaDevices.getUserMedia` webcam stream captured to hidden `<canvas>` (`0.85`/`0.9` JPEG base64); movable/resizable PIP overlay with `Live` toggle | Vision LLM textual scene/OCR descriptions streamed into chat + saved snapshots in `database/camera_captures/` | [script.js](file:///d:/PROJECTS/DEX/frontend/script.js#L440-L772) |
| **Telemetry & Controls** | Top-bar `status-badge` (Online/Offline mode toggle), `settings-panel` checkboxes (`localStorage`), `new-chat-btn`, slide-in toggles | Left slide-in **Activity Flow** sidebar (15 color-coded routing steps), right slide-in **Live Search** widget (Tavily AI answer + scored source cards), animated 3D **WebGL Orb**, toast notifications | [index.html](file:///d:/PROJECTS/DEX/frontend/index.html), [orb.js](file:///d:/PROJECTS/DEX/frontend/orb.js), [style.css](file:///d:/PROJECTS/DEX/frontend/style.css) |
| **Async Task Viewer** | Query parameter `?task_id=<uuid8>` auto-opened or triggered via `.bg-task-card` button | `viewer.html` polls `/tasks/{task_id}` at `1 s` intervals (max 120 polls), rendering downloadable PNG images or an editable `<textarea>` with word/char count and `.txt`/`.md` download | [viewer.html](file:///d:/PROJECTS/DEX/frontend/viewer.html) |
| **CLI Interface** | `python test.py` terminal prompt (`1`=General, `2`=Realtime, `/history`, `/clear`, `/quit`) | Formatted console output and session history listing | [test.py](file:///d:/PROJECTS/DEX/test.py) |

*Table 5.4: Summary of Frontend Input and Output Mechanisms*

#### Actual Application Screenshots

`[TO BE PROVIDED: Actual rendered application UI screenshots (splash.html, main chat workspace in Online/Offline modes, Activity/Search sidebars, PIP Vision overlay, and viewer.html) are not stored inside the repository and must be captured and inserted prior to final hardcopy binding. Note: 11 raw webcam test frames reside in database/camera_captures/, and branding icons logo.ico/logo.png reside in frontend/img/.]`

---

## Chapter 6: Transition Phase

### 6.1 Report of Alpha Testing

#### Testing Methodology

Per engineering best practices, Alpha testing for D.E.X is documented strictly from **verifiable executed evidence** without fabricating unexecuted results, separating:
1. **Executed Automated Unit Tests (`alpha_tests.py`):** A 20-test `unittest` suite executed directly against D.E.X source modules to verify utilities, cognitive brain rule fallbacks, task parsing, URL/search builders, concurrent `TaskManager` lifecycle, session validation/persistence, mode guards, and configuration parsing.
2. **Observed Full-Stack Runtime Telemetry (`logs.txt` & `database/`):** Real HTTP, SSE, Groq, FAISS, and Kokoro-ONNX logs recorded during live execution of the application on Python 3.12 (`2026-08-27`).
3. **Proposed End-to-End Integration & UI Test Cases:** Formal test scenarios covering browser UI, webcam hardware, GGUF offline model loading, and live Pollinations/Tavily integration that could not be executed inside the offline sandboxed verification environment.

#### Test Environment

- **Unit Test Execution Environment:** Windows 11 (`Windows-11-10.0.26200-SP0`), `AMD64 Family 25 Model 33 Stepping 2`, `CPython 3.15.2` (isolated `unittest` runner with minimal `sys.modules` stubs solely for third-party libraries absent from the base interpreter).
- **Historical Live Server Trace Environment (`logs.txt`):** `CPython 3.12 (pythoncore-3.12-64)`, Uvicorn with WatchFiles reloader on `0.0.0.0:8000`, Groq API (3 configured keys), local ONNX BGE-small FAISS index, and Kokoro-ONNX (`af_bella`, `+20%`).

#### Executed Alpha Unit Test Cases (`alpha_tests.py`)

| Test ID | Module / Method Under Test | Test Input / Condition | Expected Output | Actual Observed Output | Status |
|---|---|---|---|---|---|
| **TC-01** | `key_rotation.get_next_key_pair` | `(3, True)`, `(1, True)`, `(3, False)` | `(0, 1)`, `(0, 0)`, `(None, 0)` | Returned exact expected tuples | **PASS** |
| **TC-02** | `retry.with_retry` (transient error) | Callable failing once then returning `"ok"` (`max_retries=2`) | Returns `"ok"`, called 2 times | Returned `"ok"`, `calls == 2` | **PASS** |
| **TC-03** | `retry.with_retry` (exhaustion) | Callable always raising `ValueError` | Re-raises `ValueError` | `ValueError` raised as expected | **PASS** |
| **TC-04** | `time_info.get_time_information` | No args | Non-empty formatted timestamp with comma | Valid formatted string returned | **PASS** |
| **TC-05** | `decision_types` constants | Inspect `HEAVY_INTENTS`, `INSTANT_INTENTS`, `ROUTE_TO_INTENT` | Image/content in heavy; open in instant; valid mappings | All assertions satisfied | **PASS** |
| **TC-06** | `BrainService._rule_based_primary` | `"Hello"`, `"What am I holding?"`, `"Open YouTube"`, `"Latest news today"`, `"Open webcam"` | `general`, `camera`, `task`, `realtime`, `task` | All 5 classifications matched | **PASS** |
| **TC-07** | `BrainService.classify_task` (fast path) | `"turn on camera"`, `"stop camera"` | `["open_webcam"]`, `["close_webcam"]` via `"rule-fast"` | Matched with `method == "rule-fast"` | **PASS** |
| **TC-08** | `BrainService._parse_task_decisions` | `"open youtube, play Shape of You, general how are you"` | `[("open", "youtube"), ("play", "Shape of You")]` (skips `general`) | Returned `[("open", "youtube"), ("play", "Shape of You")]` (note: logged harmless warning on `"general"` skip) | **PASS** |
| **TC-09** | `BrainService.extract_task_payloads` | `[("open", "github"), ("play", "Lo-fi Beats")]` | `INTENT_OPEN` -> `https://github.com`; `INTENT_PLAY` -> `"Lo-fi Beats"` | Payloads matched identically | **PASS** |
| **TC-10** | `BrainService._clean_thinking` & `vision_service._clean_thinking_tags` | `"<think>reasoning</think>\nfinal category"` | Strips `<think>` block, returns clean output | Returned `"final category"` and `"A black mug."` | **PASS** |
| **TC-11** | `groq_service` helpers | `{}` braces, key masking, 429 check, 6x repeated loop | Escaped `{{}}`, `gsk_1234...cdef`, `True`, truncated text | All 6 helper assertions passed | **PASS** |
| **TC-12** | `TaskExecutor._validate_url` | `"example.com"`, `"javascript:alert(1)"` | `"https://example.com"` and `None` (reject non-HTTP scheme) | `"example.com"` ok; `"javascript:alert(1)"` returned `'https://javascript:alert(1)'` instead of `None` | **FAIL** |
| **TC-13** | `TaskExecutor` search & play builders | `"FastAPI SSE"`, `"Python tutorial"`, `"Believer"` | Properly percent-encoded Google & YouTube URLs | Exact encoded URLs returned | **PASS** |
| **TC-14** | `TaskExecutor.execute` (instant batch) | `INTENT_OPEN` + `INTENT_OPEN_WEBCAM` | `TaskResponse` with `wopens` and `cam={"action":"open"}` | Returned expected `TaskResponse` | **PASS** |
| **TC-15** | `TaskManager` async content execution | Submit `INTENT_CONTENT` with mocked `generate_content` | Transitions `running` $\rightarrow$ `completed` with text payload | Completed asynchronously with expected text | **PASS** |
| **TC-16** | `TaskManager` failure & TTL cleanup | Mocked `RuntimeError` + expired `created_at` (`-4000s`) | Status `failed` with error message; removed by `cleanup_old()` | Marked `failed`, then purged (`None`) | **PASS** |
| **TC-17** | `ChatService` validation & disk reload | Traversal IDs (`../etc/passwd`, `bad\id`, 256 chars) + valid save/load | Rejects bad IDs; saves JSON and reloads `format_history_for_llm` | All bad IDs rejected; history reloaded cleanly | **PASS** |
| **TC-18** | `ChatService.set_mode("offline")` guard | `local_llm_service.is_available() == False` | Raises `ValueError` | Raised `ValueError` as expected | **PASS** |
| **TC-19** | `ChatService.set_mode("hybrid_invalid")` | Invalid mode string `"hybrid_invalid"` | Raises `ValueError` (matching `/api/mode` exception handler) | Returned `"online"` silently without raising `ValueError` | **FAIL** |
| **TC-20** | `config` numeric/constant parsing | Inspect `TTS_SPEED`, `TTS_SAMPLE_RATE`, `CHUNK_SIZE`, etc. | `float`, `> 0`, `1000`, `200`, `10`, `32000` | All configuration constants matched | **PASS** |

*Table 6.1: Executed Alpha Unit Test Suite Results (`alpha_tests.py` — 20 Executed Cases: 18 Passed, 2 Failed, `0.031 s`)*

#### Observed Runtime Integration Telemetry (`logs.txt`)

| Trace Step | Request / Operation | Observed Telemetry (`logs.txt`, `2026-08-27`) | Observation / Status |
|---|---|---|---|
| **RT-01** | Initial UI & Static Asset Serving | `GET / -> 302 (0.001s)`; `GET /app/ -> 200 (0.003s)`; `style.css (0.002s)`; `orb.js (0.006s)`; `script.js (0.021s)`; `starter_1..10.mp3 -> 200` | **PASS** (Minor defect: `GET /app/img/logo.svg -> 404 (0.016s)` due to missing `.svg`; `.ico`/`.png` exist) |
| **RT-02** | Health & Mode Polling | `GET /health -> 200 (0.001s)`; `GET /api/mode -> 200 (0.068s / 0.000s)` | **PASS** |
| **RT-03** | Unified Chat Streaming (`"Tell me a fun fact"`) | `session_get_or_create: 0.000053s`; `BRAIN-PRIMARY -> general (704 ms, llm)`; `vector_db: 0.008s` (10 chunks); `first_chunk: 1.029s` (key #2/3); `groq_stream_total: 1.103s` (36 chunks); Total `1.82s`; JSON saved (`0.000s`) | **PASS** (Verified persisted in `chat_721e331659e34010b7421b331ecfdd93.json`) |
| **RT-04** | Inline Kokoro-ONNX TTS Generation | Two streamed segments synthesized in `2455 ms` and `3225 ms` (Note: `phonemizer` logged `words count mismatch` warnings) | **PASS** |
| **RT-05** | Uvicorn Reloader Stdout Logging | `TeeStream.flush()` raised `OSError: [Errno 22] Invalid argument` in spawned Windows reloader child during access-log emission | **DEFECT OBSERVED** (Non-fatal to HTTP responses, clutters `logs.txt`) |

*Table 6.2: Observed Runtime Integration Telemetry from `logs.txt`*

#### Proposed Full-Stack Integration and UI Test Cases (Not Executed in Offline Sandbox)

| Proposed ID | Target Workflow / Endpoint | Expected Result | Execution Status |
|---|---|---|---|
| **PT-01** | `POST /chat/realtime/stream` with live `TAVILY_API_KEY` | Emits `searching_web`, `search_results` payload, and grounded answer | `[PROPOSED - NOT EXECUTED IN SANDBOX]` |
| **PT-02** | `POST /chat/dex/stream` with `CAMERA_BYPASS_TOKEN` + live webcam frame | Vision LLM describes scene (`qwen/qwen3.8-27b`) and saves `.jpg` to `camera_captures/` | `[PROPOSED - NOT EXECUTED IN SANDBOX]` (11 prior captures exist in `database/camera_captures/`) |
| **PT-03** | `POST /chat/dex/stream` heavy intent (`"Generate image of a cat"`) + `viewer.html` | Returns `task_id`, polls `/tasks/{id}`, serves `1024x1024` PNG from `/tasks/{id}/image` | `[PROPOSED - NOT EXECUTED IN SANDBOX]` |
| **PT-04** | `POST /api/mode` (`offline`) with `.gguf` model in `models/llm/` | Loads GGUF via `llama-cpp-python` and streams local completion | `[PROPOSED - NOT EXECUTED IN SANDBOX]` (`models/llm/` currently empty) |
| **PT-05** | `dex.py` PyWebView splash-to-workspace transition & `cleanup_server()` | Splash animates to 100%, resizes to `1280x800`, kills Uvicorn tree on close | `[PROPOSED - NOT EXECUTED IN SANDBOX]` |
| **PT-06** | Win32 OS automation (`launch_app`, `LockWorkStation`, `ImageGrab`, media keys) | Target app opens, workstation locks, screenshot saved, system volume changes | `[PROPOSED - NOT EXECUTED IN SANDBOX]` |
| **PT-07** | Browser Web Speech continuous listening & `voiceInterrupt` barge-in | User speech interrupts active `TTSPlayer` playback and submits next query | `[PROPOSED - NOT EXECUTED IN SANDBOX]` |

*Table 6.3: Proposed Full-Stack Integration and UI Test Cases (Pending Live Harness Execution)*

#### Testing Results and Observations

1. **Automated Unit Suite Outcome:** Out of `20` executed test cases, **`18` passed (`90.0%`)** and **`2` failed (`10.0%`)**, uncovering two genuine input-validation defects:
   - *Defect 1 (`TC-12`):* `TaskExecutor._validate_url()` prepends `"https://"` before validating `urlparse(u).scheme`, bypassing scheme rejection for inputs such as `"javascript:alert(1)"`.
   - *Defect 2 (`TC-19`):* `ChatService.set_mode()` silently returns `self.active_mode` on unrecognized mode strings instead of raising `ValueError`, making the `except ValueError:` HTTP 400 guard in `app/main.py` unreachable.
2. **Code-Level & Log Audit Findings:**
   - `TC-08` revealed a minor control-flow redundancy in `BrainService._parse_task_decisions()` where `continue` skips `matched = True` for `"general"`/`"realtime"` prefixes, triggering a harmless fallback warning log.
   - `logs.txt` documented a real `404` request for `/app/img/logo.svg` (linked in HTML `<head>` while only `logo.ico`/`logo.png` exist) and `OSError: [Errno 22]` inside Windows child processes inheriting `TeeStream`.

---

### 6.2 DSLOC and Cost Estimation Using DSLOC

#### Source Lines of Code Estimation

Actual **Delivered Source Lines of Code (DSLOC)** was measured directly across the entire `d:\PROJECTS\DEX` repository using automated line inspection (`analyze_repo.py`), excluding empty lines and single-line comments (`#` for Python; `//`, `/*`, `*` for JS/CSS; `<!--` for HTML). Note that blank/comment classification counts physical source lines (`SLOC = Total - Blank - Comment`).

| File Path | Language | Total Lines | Blank Lines | Comment Lines | Delivered SLOC |
|---|---|---|---|---|---|
| `dex.py` | Python | 187 | 42 | 12 | 133 |
| `run.py` | Python | 62 | 14 | 0 | 48 |
| `config.py` | Python | 167 | 46 | 0 | 121 |
| `test.py` | Python | 283 | 54 | 32 | 197 |
| `app/__init__.py` | Python | 0 | 0 | 0 | 0 |
| `app/generate_thinking_audio.py` | Python | 161 | 37 | 4 | 120 |
| `app/main.py` | Python | 935 | 178 | 35 | 722 |
| `app/models.py` | Python | 80 | 19 | 4 | 57 |
| `app/services/__init__.py` | Python | 0 | 0 | 0 | 0 |
| `app/services/brain_service.py` | Python | 987 | 232 | 0 | 755 |
| `app/services/chat_service.py` | Python | 746 | 136 | 11 | 599 |
| `app/services/decision_types.py` | Python | 44 | 3 | 0 | 41 |
| `app/services/groq_service.py` | Python | 596 | 127 | 13 | 456 |
| `app/services/local_llm_service.py` | Python | 144 | 31 | 3 | 110 |
| `app/services/onnx_embed_service.py` | Python | 96 | 19 | 4 | 73 |
| `app/services/realtime_service.py` | Python | 364 | 59 | 5 | 300 |
| `app/services/task_executor.py` | Python | 559 | 104 | 6 | 449 |
| `app/services/task_manager.py` | Python | 158 | 38 | 0 | 120 |
| `app/services/tts_service.py` | Python | 77 | 10 | 1 | 66 |
| `app/services/vector_store.py` | Python | 228 | 35 | 12 | 181 |
| `app/services/vision_service.py` | Python | 165 | 30 | 0 | 135 |
| `app/utils/__init__.py` | Python | 0 | 0 | 0 | 0 |
| `app/utils/key_rotation.py` | Python | 12 | 5 | 0 | 7 |
| `app/utils/logger.py` | Python | 60 | 14 | 0 | 46 |
| `app/utils/retry.py` | Python | 49 | 11 | 1 | 37 |
| `app/utils/time_info.py` | Python | 5 | 1 | 0 | 4 |
| `frontend/index.html` | HTML | 222 | 0 | 0 | 222 |
| `frontend/splash.html` | HTML | 249 | 22 | 2 | 225 |
| `frontend/viewer.html` | HTML | 525 | 3 | 0 | 522 |
| `frontend/orb.js` | JavaScript + GLSL | 274 | 24 | 76 | 174 |
| `frontend/script.js` | JavaScript | 1,642 | 61 | 0 | 1,581 |
| `frontend/style.css` | CSS | 1,669 | 191 | 3 | 1,475 |
| **Total (32 files, 29 non-empty)** | **All** | **10,746** | **1,546** | **224** | **8,976** |

*Table 6.4: Module-Wise Delivered Source Lines of Code (DSLOC) Inventory*

#### Module-Wise Code Distribution

| Grouping Basis | Category | Delivered SLOC | Share (%) |
|---|---|---|---|
| **By Subsystem Group** | Backend Core (`app/`) | `4,278` | `47.66%` |
| **By Subsystem Group** | Web & Desktop UI (`frontend/`) | `4,199` | `46.78%` |
| **By Subsystem Group** | Root Launchers, Config & CLI (`dex.py`, `run.py`, `config.py`, `test.py`) | `499` | `5.56%` |
| **By Language** | Python (`.py`) | `4,777` | `53.22%` |
| **By Language** | JavaScript / GLSL (`.js`) | `1,755` | `19.55%` |
| **By Language** | CSS (`.css`) | `1,475` | `16.43%` |
| **By Language** | HTML + Embedded JS/CSS (`.html`) | `969` | `10.80%` |
| **Full-Stack Total** | **All Delivered Source Code** | **`8,976` (`8.976 KLOC`)** | **100.00%** |

*Table 6.5: Language-Wise and Subsystem-Wise DSLOC Distribution*

*(Note: For full transparency, pure imperative code excluding CSS/HTML structural styling—Python `4,777` + JS `1,755`—totals `6,532` SLOC; however, because `splash.html` and `viewer.html` embed substantial application CSS/JavaScript directly and `style.css` implements interactive state animations and responsive layout rules, full-stack authored DSLOC of `8,976` SLOC = `8.976 KLOC` is used consistently with the DFP backfiring benchmark.)*

#### Development Effort Estimation & Cost Estimation Formulas and Calculations

Applying the identical **Basic COCOMO (Organic Mode)** coefficients ($a = 2.4$, $b = 1.05$, $c = 2.5$, $d = 0.38$) and illustrative rate ($\text{₹}35,000/\text{PM}$) established in Section 3.5 to the measured $\text{KLOC}_{\text{DSLOC}} = 8.976$:

$$\text{Effort } (E_{\text{DSLOC}}) = 2.4 \times (8.976)^{1.05} = 2.4 \times 10.0170 = 24.04\text{ Person-Months}$$

$$\text{Schedule Duration } (\text{TDEV}_{\text{DSLOC}}) = 2.5 \times (24.04)^{0.38} = 2.5 \times 3.3484 = 8.37\text{ Months}$$

$$\text{Average Staffing } (N_{\text{DSLOC}}) = \frac{24.04}{8.37} = 2.87 \approx 3\text{ Developers}$$

$$\text{Estimated Cost } (C_{\text{DSLOC}}) = E_{\text{DSLOC}} \times \text{Rate} = 24.04076 \times \text{₹}35,000 = \text{₹}841,426.67$$

| Estimation Metric | Formula / Parameter | Computed Value |
|---|---|---|
| **Measured Delivered Size ($\text{KLOC}_{\text{DSLOC}}$)** | $\sum \text{SLOC} / 1000$ | `8.976 KLOC` |
| **Estimated Effort ($E_{\text{DSLOC}}$)** | $2.4 \times (8.976)^{1.05}$ | `24.04 PM` |
| **Estimated Duration ($\text{TDEV}_{\text{DSLOC}}$)** | $2.5 \times (24.04)^{0.38}$ | `8.37 Months` |
| **Average Team Size ($N_{\text{DSLOC}}$)** | $E_{\text{DSLOC}} / \text{TDEV}_{\text{DSLOC}}$ | `2.87 Persons` |
| **Estimated Project Cost ($C_{\text{DSLOC}}$)** | $E_{\text{DSLOC}} \times \text{₹}35,000/\text{PM}$ | `₹841,426.67` |

*Table 6.6: DSLOC-Based Basic COCOMO Effort, Duration, and Cost Calculation*

---

### 6.3 Cost Variation Between DFP and DSLOC

#### Comparative Cost Estimation Table

$$\text{Absolute Variation} = \text{Metric}_{\text{DSLOC}} - \text{Metric}_{\text{DFP}}, \qquad \text{Percentage Variation (\%)} = \left(\frac{\text{Metric}_{\text{DSLOC}} - \text{Metric}_{\text{DFP}}}{\text{Metric}_{\text{DFP}}}\right) \times 100$$

| Metric | DFP Estimate (Inception) | DSLOC Actual (Transition) | Absolute Variation ($\text{DSLOC} - \text{DFP}$) | Percentage Variation (%) |
|---|---|---|---|---|
| **Code Size (KLOC)** | `9.234 KLOC` | `8.976 KLOC` | `-0.258 KLOC` | `-2.79%` |
| **Development Effort (PM)** | `24.77 PM` | `24.04 PM` | `-0.73 PM` | `-2.93%` |
| **Schedule Duration (Months)** | `8.46 Months` | `8.37 Months` | `-0.09 Months` | `-1.06%` |
| **Average Staffing (Persons)** | `2.93 Persons` | `2.87 Persons` | `-0.06 Persons` | `-2.05%` |
| **Estimated Cost (INR)** | `₹866,839.41` | `₹841,426.67` | `-₹25,412.75` | `-2.93%` |

*Table 6.7: Comparative Cost and Effort Analysis Between DFP and DSLOC*

```mermaid
xychart-beta
    title "DFP vs. DSLOC Size, Effort, Duration, and Cost Comparison"
    x-axis ["Size (KLOC)", "Effort (PM)", "Duration (Months)", "Cost (Lakhs INR)"]
    y-axis "Magnitude" 0 --> 28
    bar [9.234, 24.77, 8.46, 8.67]
    bar [8.976, 24.04, 8.37, 8.41]
```

*Figure 6.1: Comparative Visualization of DFP (Series 1) vs. DSLOC (Series 2) Size, Effort, Duration, and Cost Estimates*

#### Explanation of Differences Between Both Estimation Methods

The DFP forecast (`₹866,839.41`) and the post-construction DSLOC measurement (`₹841,426.67`) converge tightly within **`-2.93%`**, demonstrating strong calibration between functional requirements and implemented code volume. The slight negative variance (`-0.258 KLOC` / `-2.93%` cost) is explained by four architectural factors:

1. **High-Level Library Reuse & Inheritance:** Delegating LLM prompt templates, FAISS indexing, ONNX execution, and Kokoro synthesis to concise library bindings (`langchain-groq`, `onnxruntime`, `kokoro-onnx`) and reusing `GroqService` via `RealtimeGroqService` inheritance compressed backend code density below the generic `50 LOC/FP` industry average.
2. **Zero-Build Vanilla Web Frontend:** Authoring `frontend/` directly in HTML5, CSS3, and ES6 JavaScript eliminated framework boilerplate (e.g., TypeScript configuration, state reducers, and bundler scaffolding) that typically inflates UI line counts.
3. **Methodological Perspective Differences:** DFP measures *functional complexity visible across the system boundary* before coding begins (capturing data files, external APIs, and 14 qualitative system characteristics), whereas DSLOC measures *physical lexical lines delivered*, which reflects Python's concise expressiveness and declarative `SITE_MAP`/`APP_MAP` tables.
4. **Deferral of Roadmap Items (`changes.txt`):** Certain future roadmap features (e.g., native streaming Speech-to-Speech and 4-image batch diffusion) remained outside the executed Construction scope, keeping delivered DSLOC lean relative to functional complexity.

---

## Chapter 7: Limitations and Future Enhancement

### Existing Technical Limitations

1. **Unpopulated Offline GGUF Weight Directory at Audit Time:** Although `LocalLlmService` (`app/services/local_llm_service.py`) and `/api/mode` switching are fully implemented, `models/llm/` contained zero `.gguf` files at repository inspection time, leaving Offline Mode disabled until a user supplies a quantized model.
2. **API Key Rotation Wrap-Around Defect (`groq_service.py`):** In `_invoke_llm` (line 252) and `_stream_llm` (line 366), the fallback guard checks `if i < n - 1:` using the rotated index `i` rather than the attempt counter `j < n - 1`. Consequently, when `key_start_index` starts on the last key (`n - 1`), failover terminates prematurely without wrapping back to key index `0` (unlike `VisionService._call_groq`, which properly checks `j < n - 1`).
3. **Non-Exponential Backoff in `with_retry` (`app/utils/retry.py`):** While documented as exponential backoff, `with_retry()` sleeps a constant `initial_delay` on every retry because `initial_delay *= 2` is omitted.
4. **URL Validation & Mode Guard Edge Defects:** Confirmed in Alpha testing (`TC-12` and `TC-19`), `TaskExecutor._validate_url()` prepends `"https://"` before inspecting URI schemes, and `ChatService.set_mode()` ignores invalid mode strings silently instead of raising `ValueError`.
5. **Minor Streaming, Asset & Logging Quirks:**
   - `frontend/index.html` and `splash.html` reference `img/logo.svg` (producing a `404` in `logs.txt`), whereas `frontend/img/` holds `logo.ico` and `logo.png`.
   - `TeeStream.flush()` triggers `OSError: [Errno 22]` under Uvicorn's Windows WatchFiles reloader child processes.
   - `app/main.py` line 516 contains an inverted early-return (`if tts_enabled: return`) inside `_yield_completed_audio()`, though `_drain_ready()` at line 555 and post-loop draining still deliver audio frames; `TTSPlayer._playB64()` labels WAV payloads as `data:audio/mp3;base64,`, relying on browser header sniffing.
   - `RealtimeGroqService.stream_response()` omits forwarding `key_start_index` to `self._stream_llm()`.

### Functional Limitations

Measured directly against the roadmap and legacy `GlaDOS` feature audit in [changes.txt](file:///d:/PROJECTS/DEX/changes.txt):

1. **No Application Termination (`Close App`) Action:** D.E.X launches desktop applications (`APP_MAP`), but does not implement process termination (`taskkill` by intent).
2. **No Automatic Web Fallback for Unrecognized Apps:** `TaskExecutor._do_open()` constructs `https://www.<query>.com` for unknown names rather than querying a search engine for the canonical official URL.
3. **Single-Image Pollinations Dependency:** Image generation fetches one `1024x1024` image from Pollinations.ai without 4-image batch variations or local diffusion fallback, making it sensitive to external rate limits.
4. **No Smart Voice Truncation or Native STS:** Kokoro-ONNX synthesizes entire long-form replies (except background `content` tasks routed to `viewer.html`), and speech input still depends on browser Web Speech API rather than an end-to-end streaming Speech-to-Speech (STS) model.
5. **No Multi-Language Voice Auto-Translation:** Foreign-language voice transcripts are passed directly to `BrainService` without an intermediate translation normalizer.

### Implementation Constraints

- **Single-User, Single-Worker Architecture:** `ChatService.sessions` and `TaskManager._tasks` store volatile state in local process memory, preventing multi-worker Uvicorn scaling (`--workers > 1`) without externalizing session/task state to Redis or SQL.
- **Windows Platform Coupling:** Win32 `ctypes.windll` calls (`LockWorkStation`, `keybd_event`, `SetCurrentProcessExplicitAppUserModelID`), `os.startfile`, and `taskkill` restrict full desktop automation exclusively to Windows hosts.
- **Static Startup Vector Index:** `VectorStoreService.create_vector_store()` indexes `learning_data/*.txt` and `chats_data/*.json` once during server startup (`lifespan`); conversations saved during an active run are indexed only on subsequent restarts.
- **Browser API Dependencies:** Continuous voice recognition (`webkitSpeechRecognition`) is restricted or degraded on non-Chromium browsers (explicitly warned via `isSafariOrIOS()` in `script.js`).

### Potential Future Enhancements and Extensions

1. **Native Speech-to-Speech (STS) Streaming Pipeline:** Replace browser-dependent Web Speech STT + segmented Kokoro-ONNX synthesis with a unified full-duplex local audio-to-audio or Whisper-ONNX + streaming Kokoro WebSocket pipeline.
2. **Advanced Local / Multi-Variation Image Generation:** Integrate Diffusers/SDXL-Turbo or Flux local pipelines alongside configurable 4-variation grids in `viewer.html`.
3. **Incremental Hot-Reloading Vector Store & 3NF SQLite Backend:** Add dynamic `FAISS.add_documents()` updates after each chat turn and migrate JSON/in-memory state to a 3NF/BCNF SQLite store (`aiosqlite`) to support multi-session querying and history search.
4. **Process Lifecycle & Smart Voice Enhancements:** Implement `INTENT_CLOSE_APP`, smart DuckDuckGo/Tavily URL resolution for unknown apps, 2-sentence voice truncation for verbose responses (`"The rest of the answer is on your screen"`), and a `"Open in VS Code / Notepad"` button in `viewer.html`.
5. **Defect Remediation & Automated CI Pytest Suite:** Fix the 2 Alpha test defects (`_validate_url` scheme ordering and `set_mode` exception), correct `j < n - 1` wrap-around in `GroqService`, replace `logo.svg` references with `logo.png`/`logo.ico`, and migrate `scratch/alpha_tests.py` into a permanent CI-executed `tests/` suite using `fastapi.testclient.TestClient`.

---

## Chapter 8: Conclusions

### Summary of the Developed Project

**D.E.X (Digital Entity eXperience)** demonstrates a complete, architecturally cohesive hybrid AI assistant tailored for personal Windows workstations. By unifying a FastAPI asynchronous backend (`4,278` SLOC), a zero-build glassmorphic WebGL frontend (`4,199` SLOC), and a native PyWebView desktop shell (`499` root SLOC across launchers/config/CLI—totaling `8,976` SLOC across 29 non-empty source files), D.E.X bridges high-throughput Groq cloud reasoning (`openai/gpt-oss-120b`, `gpt-oss-20b`, `qwen/qwen3.8-27b`) with privacy-preserving local neural models (`BAAI/bge-small-en-v1.5` via ONNX Runtime, `Kokoro-ONNX` 24 kHz TTS, and `llama-cpp-python` GGUF inference).

### Achievement of Project Objectives

1. **Hybrid Online–Offline Execution Architecture:** *Achieved* via `ChatService.active_mode`, `/api/mode` REST switching, multi-key Groq failover, and `LocalLlmService` auto-discovery of `.gguf` models in `models/llm/`.
2. **Two-Stage Cognitive Brain & Intent Routing:** *Achieved* via `BrainService` (`classify_primary` + 18-shot `classify_task` + `extract_task_payloads`), separating instant actions (`TaskExecutor`) from asynchronous background tasks (`TaskManager`) with deterministic rule-based fallbacks.
3. **Lightweight Local RAG Memory:** *Achieved* by eliminating PyTorch boot overhead through `OnnxEmbeddings` (`onnxruntime` + Rust `tokenizers`) paired with MD5-validated FAISS caching, delivering `8 ms` context retrieval in observed logs.
4. **Low-Latency Local Neural Speech:** *Achieved* via pre-warmed `Kokoro-ONNX`, lookahead sentence buffering across a 4-worker `_tts_pool`, 10 pre-generated starter MP3 cues, and client-side voice barge-in interruption.
5. **Multimodal Vision & OS Automation:** *Achieved* via live PIP webcam capture, base64 vision analysis, Win32 workstation lock/media controls, desktop app launching, screenshot capture, and animated WebGL 3D orb feedback.

### Key Findings

1. **ONNX Edge Acceleration Eliminates RAG Bottlenecks:** Replacing PyTorch embeddings with ONNX Runtime (`384`-dimensional normalized vectors) and MD5 disk caching enabled `8 ms` vector retrieval (`logs.txt`) and responsive startup without GPU dependency for embeddings.
2. **Two-Stage Routing Balances Latency and Accuracy:** Using a fast `20B` classification stage (`704 ms` observed in `logs.txt`) before invoking `120B` generation, Tavily search, or Win32 tasks prevents unnecessary web queries and isolates asynchronous image/content jobs cleanly.
3. **Cost Estimation Convergence:** Inception-phase Albrecht Function Point Analysis (`184.68 DFP` $\rightarrow$ `9.234 KLOC`, `24.77 PM`, `₹866,839.41`) aligned within `-2.93%` of Transition-phase measured DSLOC (`8.976 KLOC`, `24.04 PM`, `₹841,426.67`), validating both the functional decomposition and the `50 LOC/FP` blended gearing model.
4. **Empirical Alpha Testing Value:** Executing 20 automated unit tests (`18 PASS`, `2 FAIL`) alongside real `logs.txt` inspection exposed actionable boundary bugs (`_validate_url` scheme ordering, `set_mode` invalid mode handling, `logo.svg` 404, and `TeeStream` reloader flush error) that static code review alone could overlook.

### Final Outcomes and Contributions

The project delivers a functional, extensible desktop and web AI assistant codebase accompanied by full Unified Process lifecycle documentation—spanning SRS, UML object/dynamic/functional/database models, source implementation analysis, transparent Alpha testing telemetry, and comparative DFP/DSLOC engineering cost auditing—ready for academic evaluation and incremental future extension into native full-duplex Speech-to-Speech computing.

---

## Bibliography/References

[1] P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W.-t. Yih, T. Rocktäschel, S. Riedel, and D. Kiela, "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks," in *Advances in Neural Information Processing Systems (NeurIPS)*, vol. 33, pp. 9459–9474, 2020. [Online]. Available: https://arxiv.org/abs/2005.11401

[2] J. Johnson, M. Douze, and H. Jégou, "Billion-Scale Similarity Search with GPUs," *IEEE Transactions on Big Data*, vol. 7, no. 3, pp. 535–547, Jul.–Sep. 2021, doi: 10.1109/TBDATA.2019.2921572.

[3] S. Xiao, Z. Liu, P. Zhang, N. Muennighoff, D. Lian, and J.-Y. Nie, "C-Pack: Packed Resources For General Chinese Embeddings," in *Proc. 47th International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR '24)*, 2024 (arXiv:2309.07597, 2023). [Online]. Available: https://arxiv.org/abs/2309.07597

[4] H. Touvron, T. Lavril, G. Izacard, X. Martinet, M.-A. Lachaux, T. Lacroix, B. Rozière, N. Goyal, E. Hambro, F. Azhar, A. Rodriguez, A. Joulin, E. Grave, and G. Lample, "LLaMA: Open and Efficient Foundation Language Models," *arXiv preprint arXiv:2302.13971*, 2023. [Online]. Available: https://arxiv.org/abs/2302.13971

[5] A. Yang, B. Yang, B. Hui, B. Zheng, B. Yu, C. Zhou, C. Li, C. Li, D. Liu, F. Huang, et al., "Qwen2 Technical Report," *arXiv preprint arXiv:2407.10671*, 2024. [Online]. Available: https://arxiv.org/abs/2407.10671

[6] Y. A. Li, C. Han, V. S. Raghavan, G. Mischler, and N. Mesgarani, "StyleTTS 2: Towards Human-Level Text-to-Speech through Style Diffusion and Adversarial Training with Large Speech Language Models," in *Advances in Neural Information Processing Systems (NeurIPS)*, vol. 36, 2023 (arXiv:2306.07691). [Online]. Available: https://arxiv.org/abs/2306.07691

[7] S. Gustavson, "Simplex Noise Demystified," Linköping University, Technical Report, Mar. 2005. [Online]. Available: https://weber.itn.liu.se/~stegu/simplexnoise/simplexnoise.pdf

[8] A. J. Albrecht and J. E. Gaffney, Jr., "Software Function, Source Lines of Code, and Development Effort Prediction: A Software Science Validation," *IEEE Transactions on Software Engineering*, vol. SE-9, no. 6, pp. 639–648, Nov. 1983.

[9] B. W. Boehm, C. Abts, A. W. Brown, S. Chulani, B. K. Clark, E. Horowitz, R. Madachy, D. J. Reifer, and B. Steece, *Software Cost Estimation with COCOMO II*. Upper Saddle River, NJ, USA: Prentice Hall, 2000, ISBN: 978-0-13-026692-7.

[10] R. S. Pressman and B. R. Maxim, *Software Engineering: A Practitioner's Approach*, 9th ed. New York, NY, USA: McGraw-Hill Education, 2020, ISBN: 978-1-259-87297-6.

[11] thewh1teagle, "kokoro-onnx: TTS with Kokoro and ONNX Runtime," GitHub Repository, 2024–2025. [Online]. Available: https://github.com/thewh1teagle/kokoro-onnx

[12] S. Ramírez, "FastAPI Documentation — Modern, Fast (High-Performance) Web Framework for Building APIs with Python," Tiangolo / FastAPI. [Online]. Available: https://fastapi.tiangolo.com/

[13] R. Sirokov, "pywebview — Build GUI for Your Python Program with JavaScript, HTML, and CSS," pywebview Documentation. [Online]. Available: https://pywebview.flowrl.com/

[14] Microsoft ONNX Runtime Contributors, "ONNX Runtime: Cross-Platform, High Performance ML Inferencing and Training Accelerator." [Online]. Available: https://onnxruntime.ai/

[15] A. Betlen and G. Gerganov, "llama-cpp-python: Python Bindings for llama.cpp," GitHub Repository. [Online]. Available: https://github.com/abetlen/llama-cpp-python

[16] Groq, Inc., "GroqCloud API Documentation." [Online]. Available: https://console.groq.com/docs

[17] Tavily, "Tavily AI Search API Documentation." [Online]. Available: https://docs.tavily.com/

[18] Pollinations.ai, "Pollinations Open-Source Generative Media API." [Online]. Available: https://pollinations.ai/

[19] LangChain, Inc., "LangChain Python Documentation." [Online]. Available: https://python.langchain.com/

[20] Mozilla Developer Network (MDN), "Web Speech API, MediaDevices.getUserMedia(), Server-Sent Events, and WebGL API Specifications." [Online]. Available: https://developer.mozilla.org/
