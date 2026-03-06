# Jarvis - Python Voice Assistant 🤖🎙️

Jarvis is a **Python-based voice assistant** that listens to voice commands and performs tasks such as opening websites, playing music, fetching news, and answering questions using the OpenAI API.

It works similarly to assistants like **Alexa or Google Assistant**, but runs locally using **Python**.

---

# 🚀 Features

- 🎤 Voice command recognition  
- 🌐 Open popular websites (Google, YouTube, Facebook, LinkedIn)  
- 🎵 Play music from a custom music library  
- 📰 Get the latest news headlines  
- 🤖 AI-powered responses using OpenAI  
- 🔊 Text-to-Speech responses  
- 🧠 Wake word activation system  

---

# 🛠 Technologies Used

- Python  
- SpeechRecognition  
- gTTS (Google Text-to-Speech)  
- Pygame  
- OpenAI API  
- Requests  
- Webbrowser  

---

# 📂 Project Structure

```
jarvis
│
├── Mega.py           # Main voice assistant program
├── musicLibrary.py   # Music database with song and youtube links
├── Client.py         # Test script for OpenAI API
└── README.md         # Project documentation
```

---

# ⚙️ Installation

### 1️⃣ Clone the Repository

```
git clone https://github.com/yourusername/jarvis-voice-assistant.git
cd jarvis-voice-assistant
```

### 2️⃣ Install Dependencies

```
pip install speechrecognition pyttsx3 requests gtts pygame openai
```

---

# 🔑 API Setup

You need **two API keys**:

### OpenAI API

Replace this in the code:

```
api_key = "YOUR_OPENAI_API_KEY"
```

### News API

Get your key from:

https://newsapi.org

Replace in code:

```
newsapi = "YOUR_NEWS_API_KEY"
```

---

# ▶️ How It Works

Run the program:

```
python mega.py
```

The assistant starts listening.

Say the **wake word**:

```
Jarvis
```

Then give commands like:

```
Open Google
Open YouTube
Play saiyaara
Tell me the news
What is Python?
```

---

# 🎵 Music Library

Songs are stored in **musicLibrary.py**

Example:

```python
music = {
    "saiyaara": "YouTube link",
    "vlog": "YouTube link"
}
```

You can add more songs easily.

---

# 📰 News Feature

Jarvis fetches the **latest headlines from India** using the **NewsAPI** and reads them aloud.

---

# 🤖 AI Assistant

If a command is not recognized, Jarvis sends the request to the **OpenAI GPT model** to generate an intelligent response.

---

# 👨‍💻 Author

**Developed by Aryan Saini**

GitHub:  
https://github.com/aryansaini0990-max

---

⭐ If you like this project, consider giving it a **star on GitHub!**
