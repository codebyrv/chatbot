
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("API Key not found!")
    exit()

# Initialize Gemini
client = genai.Client(api_key=API_KEY)

# Create chat session
chat = client.chats.create(
    model="gemini-2.5-flash"
)

# Terminal interface
print("\n" + "=" * 45)
print("          RV AI CHATBOT")
print("=" * 45)

print("Chatbot is ready!")
print("Type 'exit' to quit")
print("Type 'clear' to clear terminal")
print("-" * 45)

# Chat loop
while True:

    try:
        # Get input from terminal
        user_message = input("\nYou: ").strip()

        # Exit chatbot
        if user_message.lower() == "exit":
            print("\nBot: Goodbye! Have a nice day.")
            break

        # Clear terminal
        if user_message.lower() == "clear":
            os.system("cls" if os.name == "nt" else "clear")
            continue

        # Empty input
        if not user_message:
            continue

        # Send message to Gemini
        response = chat.send_message(user_message)

        # Print AI response
        print("\nGemini:", response.text)

    except KeyboardInterrupt:
        print("\n\nBot: Chat ended.")
        break

    except Exception as e:
        print("\nError:", e)
