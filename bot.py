import torch
from transformers import pipeline

# If 1.5B is too slow, change this to "Qwen/Qwen2.5-0.5B-Instruct"
model_id = "Qwen/Qwen2.5-1.5B-Instruct"

print("Loading the upgraded brain...")
pipe = pipeline(
    "text-generation",
    model=model_id,
    model_kwargs={"torch_dtype": torch.float16}, 
    device_map="auto",
)

# "Short Term Memory"
messages = [
    {"role": "system", "content": "You are a helpful and concise AI assistant."},
]

print("\nChatbot is ready! (Type 'quit' to stop)")

while True:
    user_text = input("You: ")
    if user_text.lower() == "quit":
        break

    #
    messages.append({"role": "user", "content": user_text})

    # Ask the AI to think
    #makes it only give the NEW answer, not the whole history
    outputs = pipe(messages, max_new_tokens=128, return_full_text=False)
    
    bot_text = outputs[0]['generated_text']
    
    # Add what the BOT said to the memory
    messages.append({"role": "assistant", "content": bot_text})

    print(f"Bot: {bot_text}")
