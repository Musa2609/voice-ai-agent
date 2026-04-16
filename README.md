# 🎤 Voice-Controlled AI Agent

## 🚀 Overview

A local AI agent that processes voice input, understands user intent, and executes tasks such as file creation, code generation, summarization, and chat.

## 🧠 Pipeline

Audio → Speech-to-Text → Intent Classification → Tool Execution → Output

## ⚙️ Features

* 🎤 Audio input (.wav / .mp3)
* 🗣️ Speech-to-text using Whisper
* 🧠 Intent detection using Ollama (LLaMA3)
* ⚙️ Automated tool execution
* 🖥️ Interactive UI using Streamlit

## 📁 Project Structure

```
voice-ai-agent/
├── app.py
├── stt/
├── llm/
├── tools/
├── utils/
├── output/
├── temp/
```

## 🛠️ Setup

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Install and run Ollama

```
ollama run llama3
```

### 3. Run the app

```
python -m streamlit run app.py
```

## 🎯 Supported Intents

* create_file
* write_code
* summarize
* chat

## 📸 Demo

(Add your demo video link here)

## 💡 Future Improvements

* Microphone input support
* Better code generation
* Persistent memory

---
