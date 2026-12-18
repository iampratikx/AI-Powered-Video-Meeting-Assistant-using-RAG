# 🎥 AI-Powered Video & Meeting Assistant using RAG

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/Orchestration-LangChain-1C3C3C)
![ChromaDB](https://img.shields.io/badge/Vector%20DB-ChromaDB-FF6F61)
![Mistral AI](https://img.shields.io/badge/LLM-Mistral%20AI-FA520F)
![Whisper](https://img.shields.io/badge/ASR-Whisper-412991)

A Python-based **AI Video & Meeting Assistant** powered by **Retrieval-Augmented Generation (RAG)**. Give it a YouTube link or a local audio/video file. It transcribes the content locally, generates summaries and structured insights, and lets you **chat with the transcript**, using only free tools and APIs.

---

## ✨ Features

- **Flexible media input**: process YouTube links or upload local `MP4`, `MP3` and `WAV` files.
- **Audio processing & chunking**: downloads audio with `yt-dlp`, converts it to `WAV` with `ffmpeg`, and splits it into manageable chunks with `pydub`.
- **Local transcription & translation**: runs OpenAI **Whisper** locally (model size set in `.env`, CPU only, no GPU needed). Supports Hindi-to-English translation and optional **Sarvam** (`saaras:v2.5`) speech-to-text.
- **Smart summaries & insights**: uses **Mistral AI** (free API) with **LangChain LCEL** pipelines to produce a title, bullet-point summary, key findings, action items, key decisions and open questions.
- **RAG-powered Q&A**: splits the transcript into chunks, embeds them locally with **Hugging Face**, stores vectors in **ChromaDB**, and answers your questions using similarity-search retrieval.
- **Web UI & PDF export**: interactive **Streamlit** interface, with report export to PDF via **FPDF2**.

---

## 🧰 Tech Stack

| Area | Tools |
|---|---|
| Language | Python |
| UI | Streamlit |
| Audio & video | `yt-dlp`, `ffmpeg`, `pydub` |
| Transcription | OpenAI Whisper (local), Sarvam `saaras:v2.5` (optional) |
| LLM & orchestration | Mistral AI (free API), LangChain (LCEL) |
| Embeddings & vector store | Hugging Face Embeddings (MiniLM), ChromaDB |
| Export | FPDF2 |

---

## 🏗️ How It Works

```text
YouTube URL / Local file
        │
        ▼
 Audio extraction → WAV conversion → Chunking      (utils/audio_processor.py)
        │
        ▼
 Whisper / Sarvam transcription → Full transcript  (core/transcriber.py)
        │
        ├──► LangChain LCEL + Mistral → Title, summary, action items,
        │                               decisions, open questions   (main.py)
        │
        ▼
 Split (500 chars, 50 overlap) → HF embeddings → ChromaDB           (core/vector_store.py)
        │
        ▼
 Question → Retriever → Mistral → Answer grounded in transcript     (core/rag_engine.py)
```

1. **Ingestion & chunking**: `audio_processor.py` fetches audio from a YouTube URL or local file, converts it to `WAV`, and splits it into chunks.
2. **Transcription**: `transcriber.py` loads the configured Whisper model locally and transcribes each chunk into one transcript.
3. **Summarization & extraction**: LangChain LCEL chains send the transcript to Mistral AI to generate the title, summary, action items, key decisions and open questions.
4. **Vector indexing & RAG**: `vector_store.py` splits the transcript (500-character chunks, 50-character overlap), embeds it with Hugging Face, and stores it in ChromaDB (`meeting_transcript` collection). `rag_engine.py` uses it for similarity-search Q&A.

---

## 📁 Project Structure

```text
├── core/
│   ├── transcriber.py      # Loads Whisper/Sarvam models and transcribes audio chunks
│   ├── vector_store.py     # Text splitting, Hugging Face embeddings, ChromaDB setup
│   └── rag_engine.py       # RAG Q&A pipeline: Mistral LLM + ChromaDB retriever
├── utils/
│   └── audio_processor.py  # YouTube/file ingestion, WAV conversion, audio chunking
├── downloads/              # Auto-created: downloaded/processed audio
├── vector_db/              # Auto-created: ChromaDB persistence directory
├── main.py                 # Core pipeline: processing, transcription, analysis
├── requirements.txt        # Project dependencies
└── .env                    # API keys and model settings (not committed)
```

---

## 🚀 Setup & Installation

### Prerequisites
- Python 3.10+
- [`ffmpeg`](https://ffmpeg.org/download.html) installed and available on your `PATH`
- A free [Mistral AI API key](https://console.mistral.ai/)
- **8 GB+ RAM** recommended for local Whisper (no GPU required)

### 1. Clone the repository
```bash
git clone https://github.com/iampratikx/AI-Powered-Video-Meeting-Assistant-using-RAG.git
cd AI-Powered-Video-Meeting-Assistant-using-RAG
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
# or, with uv:
uv pip install -r requirements.txt
```

### 4. Configure environment variables
Create a `.env` file in the project root:
```env
MISTRAL_API_KEY=your_mistral_api_key_here
WHISPER_MODEL=small   # tiny | small | medium | large
```

### 5. Run the app
```bash
streamlit run app.py   # replace app.py with your Streamlit entry file
```

---

## 💡 Usage

1. Paste a YouTube URL or upload an `MP4`, `MP3` or `WAV` file.
2. Wait for the audio to be processed and transcribed.
3. Review the generated title, summary, key findings, action items, decisions and open questions.
4. Ask questions about the video in the chat box.
5. Export the report as a PDF.

---

## ⚙️ Configuration

| Variable | Description | Default |
|---|---|---|
| `MISTRAL_API_KEY` | API key for Mistral AI | none (required) |
| `WHISPER_MODEL` | Whisper model size: `tiny`, `small`, `medium`, `large` | `small` |

Larger Whisper models are more accurate but slower and need more RAM.

---

## 🗺️ Roadmap

- [ ] Speaker diarization for meetings
- [ ] Timestamped answers that link back to the source segment
- [ ] Support for more LLM providers
- [ ] Docker setup

---

## 🤝 Contributing

Contributions, issues and feature requests are welcome. Feel free to open an issue or submit a pull request.

---

## 👤 Author

**Pratik Chavan**
GitHub: [@iampratikx](https://github.com/iampratikx) · LinkedIn: [iampratikx](https://www.linkedin.com/in/iampratikx)

⭐ If you found this project useful, consider giving it a star!
