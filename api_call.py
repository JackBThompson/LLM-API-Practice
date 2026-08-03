# first API call to Claude

import anthropic, os
from dotenv import load_dotenv

load_dotenv()

#This loads the .env file so os.getenv() can find your ANTHROPIC_API_KEY.
# Without this, Python wouldn't know that variable exists

client = anthropic.Anthropic(api_key=os.getenv("API_KEY"))

# This creates a client object — think of it as your authenticated connection to Anthropic's servers. 
# It doesn't make any network request yet; it just sets up the credentials so future calls are authorized.

response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=500,
    system="You are a concise technical assistant."
    messages=[{"role": "user", "content": "Say hello and call me JFreak."}]
)

print(response)