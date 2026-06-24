
# AI Video Agent 

An automated AI-powered assistant designed to conceptualize, script, and streamline the video generation workflow. This project leverages Google's advanced Generative AI models to transform raw prompts into structured video concepts and execution ideas.

> **Status:**  Work in Progress (WIP) - Core Backend & LLM Integration Phase.


##  Overview

The **AI Video Agent** aims to bridge the gap between creative storytelling and automated production. By utilizing cutting-edge Large Language Models (LLMs), it acts as a co-pilot for creators—generating highly detailed scene descriptions, visual prompts, and conceptual outlines from minimal user input.

Currently, the project features a fully configured backend engine that establishes a secure connection with Google's GenAI ecosystem to process and refine creative prompts.


##  Features & Technical Highlights

* **Next-Gen LLM Integration:** Powered by the `gemini-2.5-flash` model via the modern `google-genai` SDK for low-latency, highly creative content generation.
* **Production-Ready Configuration:** Robust environment management separating secrets from the codebase using `.env` files and automated config mapping.
* **Graceful Error Handling:** Implemented structured `try-except` blocks to handle API anomalies, ensuring application stability.
* **Modular Code Architecture:** Scalable directory structure designed for future frontend and multi-modal integration.


## 🛠️ Tech Stack & Tools

* **Language:** Python 3.x
* **AI Framework:** Google GenAI SDK (`google-genai`)
* **Environment Management:** `python-dotenv`


##  Project Structure

AI_Video_Agent/
├── .env                  # Environment variables (API Keys - Git ignored)
├── .gitignore            # Specifying untracked files to ignore
├── config.py             # Configuration and environment loaders
├── ai_client.py          # Gemini API client wrapper & prompt execution
└── main.py               # Application entry point