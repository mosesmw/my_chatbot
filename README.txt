Smart AI Chatbot 
This is a local, memory-capable AI chatbot built while I was having issues with For Loops in Angela Yu's 100 Days of Code Python. Unlike basic models, this version uses an Instruction-Tuned LLM and a Conversation Buffer to remember previous parts of the chat.
Features

Short-Term Memory: Uses a Python list to store conversation history, allowing the bot to remember context.
Instruct Optimized: Uses Qwen2.5-1.5B-Instruct, a model specifically trained for high-quality dialogue.
Hardware Accelerated: Fully utilizes the GTX 960 GPU via PyTorch and the accelerate library.

Memory Efficient: Configured with float16 precision to maximize performance on older 2GB/4GB VRAM hardware.
Tech Stack

Language: Python 3.11
Deep Learning: PyTorch (CUDA 11.8)

AI Libraries: Hugging Face Transformers, Accelerate

Hardware: NVIDIA GTX 960 (Maxwell Architecture)
Prerequisites

NVIDIA Drivers (Version 450+)

Miniconda or Anaconda

At least 4GB of System RAM (and 2GB+ of VRAM)

Installation and Setup
 
Create and Activate Environment:
conda create -n pytorch_env python=3.11
conda activate pytorch_env


Install Core Dependencies:

pip install torch torchvision torchaudio --index-url download.pytorch.org
pip install transformers datasets accelerate sympy==1.13.1


How to Run
Activate the environment:
conda activate pytorch_env


Launch the bot:
python bot.py


Type quit to exit.

What I Learned (Advanced)

Hyperparameter Tuning: Learned how temperature, repetition_penalty, and max_new_tokens affect AI creativity.
Context Handling: Implemented a message list to provide memory to the LLM.
Resource Management: Managed GPU VRAM limits by selecting appropriately sized models (1.5B vs 0.5B parameters).
Advanced Debugging: Solved complex ValueError issues by installing the accelerate backend and fixing dependency mismatches.