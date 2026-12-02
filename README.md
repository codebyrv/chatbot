
# Gemini Terminal Chatbot 🤖

A terminal-based AI chatbot built using Python and Google's Gemini API. It allows users to interact with Google's Gemini AI directly through the command line and receive real-time responses.

## 🚀 Features

- Interactive terminal-based chat interface
- Powered by Google Gemini API
- Maintains conversation context during a session
- Real-time AI-generated responses
- Secure API key management using environment variables
- Error handling
- Exit and clear terminal commands

## 🛠️ Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- Python-dotenv

## 📁 Project Structure

```text
gemini-terminal-chatbot/
│
├── chatbot.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/gemini-terminal-chatbot.git
```

### 2. Navigate to the project directory

```bash
cd gemini-terminal-chatbot
```

### 3. Create a virtual environment (Optional)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔑 API Configuration

1. Visit [Google AI Studio](https://aistudio.google.com/apikey).
2. Generate a Gemini API key.
3. Create a `.env` file in the project directory.
4. Add your API key:

```env
GEMINI_API_KEY=your_api_key_here
```

**Important:** Never share your API key or upload your `.env` file to GitHub.

## ▶️ Run the Application

Start the chatbot using:

```bash
python chatbot.py
```

## 💬 Usage

Once the application starts, you can interact with the chatbot through the terminal.

Example:

```text
=============================================
          GEMINI AI CHATBOT
=============================================

Chatbot is ready!
Type 'exit' to quit
Type 'clear' to clear terminal

You: Hello!

Gemini: Hello! How can I help you today?

You: What is Python?

Gemini: Python is a high-level, general-purpose
programming language...

You: exit

Bot: Goodbye! Have a nice day.
```

### Available Commands

| Command | Description |
|---------|-------------|
| `exit` | Exit the chatbot |
| `clear` | Clear the terminal |

## 📦 Requirements

```text
google-genai
python-dotenv
```

## 🔮 Future Improvements

- Web-based chatbot interface using Django
- Save and retrieve chat conversations
- Chat history management
- Custom chatbot personalities
- Improved user interface

## 👨‍💻 Author

**Rijo Varghese**

Python Developer | Django Developer

- GitHub: [@codebyrv](https://github.com/codebyrv)
- LinkedIn: [Rijo Varghese](https://www.linkedin.com/in/rijo-varghese225/)

## 📄 License

This project is open-source and available under the MIT License.
