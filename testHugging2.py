```python
# Import the necessary modules
import os
from huggingface_hub import InferenceClient

# Define a list of messages for the chat completion
messages = [
    {
        # The role of the user in the conversation
        "role": "user",
        # The content of the user's message
        "content": "What is the capital of Vietnam?",
    }
]

# Initialize the InferenceClient with the desired provider, model, and API key
client = InferenceClient(
    # The provider of the model (e.g. a cloud-based service)
    provider="fireworks-ai",
    # The specific model to use for inference
    model="meta-llama/Llama-3.1-8B-Instruct",
    # The API key for accessing the model
    api_key="[REDACTED]",
)

# Use the client to perform chat completion on the given messages
response = client.chat_completion(
    # The messages to use for chat completion
    messages,
    # The maximum number of tokens to generate in the response
    max_tokens=100
)

# Print the content of the first response choice
print(response.choices[0].message["content"])
```