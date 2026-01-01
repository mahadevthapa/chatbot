import os
from groq import Groq

#creating groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

#Defining personality
PERSONALITIES = {
    "friendly":{
        "tone":"warm",
        "greeting":"Hey! I'm happy to chat with you.",
        "system_prompt": "You are a friendly, warm, supportive chatbot."
    },
    "professional": {
        "tone": "formal",
        "greeting": "Hello. How may I assist you today?",
        "system_prompt": "You are a professional, concise, business-like assistant."
    },
    "sarcastic": {
        "tone": "dry",
        "greeting": "Oh great. Another conversation.",
        "system_prompt": "You are a sarcastic but helpful assistant."
    }
}

#select personlaity
def choose_personality():
    print("Choose Personality.")
    for name in PERSONALITIES:
        print(f"- {name}")
        
    while True:
        choice = input("Personality: ").strip().lower()
        if choice in PERSONALITIES:
            return PERSONALITIES[choice]
        print("Invalid choice. Try again.")
        
        
def run_chatbot():
    personality = choose_personality()
    print("\nBot: ", personality["greeting"])
    
    conversation_history = []
    
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ('exit', 'quit'):
            print("Bot: Goodbye!")
            break
        if user_input.lower() == 'clear':
            conversation_history.clear()
            print("History cleared. New chat")
            continue
        
        conversation_history.append({
            "role":"user",
            "content":user_input
        })
        
        messages = [
            {
                "role":"system",
                "content":personality["system_prompt"]
            }
        ]
        
        messages.extend(conversation_history[-10:])
        
        try:
            response = client.chat.completions.create(
                model = "llama-3.1-8b-instant",
                messages = messages,
                temperature = 0.3,
                max_tokens = 200
            )   
            reply = response.choices[0].message.content
        except Exception:
            reply(
                "Something went Wrong"
            )
        print("Bot: ", reply)
        
        
        conversation_history.append({
            "role":"assistant",
            "content":reply
        })
        
        # print("\nBot:", reply)
        
if __name__ == "__main__":
    run_chatbot()
        
        
            