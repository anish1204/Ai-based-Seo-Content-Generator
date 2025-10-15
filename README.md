# 🧠 AI Blog Generator  
**Your personal SEO writing companion — powered by local LLMs (Ollama + Streamlit + Python)**  

> Automatically generate SEO-optimized blogs with keyword targeting, headings, and meta descriptions — all running locally via Dockerized Ollama models like **Mistral** or **Llama3**.

---

## ⚙️ Tech Stack  
![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit)
![Docker](https://img.shields.io/badge/Docker-Container-blue?logo=docker)
![Ollama](https://img.shields.io/badge/Ollama-LLM-green)
![REST API](https://img.shields.io/badge/API-Integration-lightgrey?logo=swagger)
![NLP](https://img.shields.io/badge/NLP-Prompt%20Engineering-yellow)

---

## 🚀 Overview
**AI Blog Generator** is an intelligent SEO content automation platform that uses **Streamlit**, **Dockerized Ollama LLMs**, and **Python** to generate long-form, SEO-optimized blogs based on user inputs.  
It integrates **prompt engineering**, **keyword optimization**, and a **modular backend** for fast and high-quality blog creation — entirely offline.

---

## 🧩 Features
- 📝 **AI-Generated SEO Blogs** with keyword optimization and meta tags  
- ⚡ **Local Inference** using Dockerized Ollama (no API costs or latency)  
- 🧠 **Prompt Engineering** for structure, tone, and readability  
- 🧱 **Modular Architecture** (`backend/`, `prompts/`, `app.py`)  
- 📊 **Custom Controls** for blog length, keywords, and model selection  
- 💾 **Download Option** for generated blogs  

---


---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```git clone https://github.com/anish1204/Ai-based-Seo-Content-Generator.git```
```cd Ai-based-Seo-Content-Generator```

Either
```python -m pip install -r requirements.txt```

Or
```python -m pip install streamlit requests```

## Install & Run Ollama via Docker

```docker pull ollama/ollama```

```docker run -d -p 11434:11434 --name ollama ollama/ollama```

```docker exec -it ollama ollama pull mistral```

```python -m streamlit run app.py```

