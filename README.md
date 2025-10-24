# 🌍 Translator — FR → EN

This project is part of my **developer portfolio**.  
It's a **translation microservice** that automatically **translates my articles from French to English**, making my content accessible to an international audience.

---

## 🚀 Run the service

To start the Docker service, simply run the following command:
```bash
sudo docker stop translator && sudo docker rm translator && sudo docker build -t translator-fr-en . && sudo docker run -d -p 7070:7070 --name translator translator-fr-en
```

---

## 🔍 Command details

| Command | Description |
|---------|-------------|
| `sudo docker stop translator` | Stops the container if it's already running |
| `sudo docker rm translator` | Removes the old container to start fresh |
| `sudo docker build -t translator-fr-en .` | Builds the Docker image from the Dockerfile |
| `sudo docker run -d -p 7070:7070 --name translator translator-fr-en` | Runs the container in detached mode and exposes port 7070 |

---

## ⚙️ How it works

The microservice receives text in French, automatically translates it into English, and returns the result as a JSON response.

It's integrated into my portfolio to provide a bilingual version of my articles.

---

## 🧠 Tech Stack

- **Node.js / Express** — Translation REST API
- **Docker** — Containerization for easy deployment
- **(Optional) OpenAI / DeepL API** — Translation provider
