import requests

# ⚡ Put your DIAL API Key here
API_KEY = "dial-8cgs24mz11f17skiwogufit8zum"

# Get all models available to your API key
response = requests.get(
    "https://ai-proxy.lab.epam.com/openai/models",
    headers={"Api-Key": API_KEY}
).json()

# Print all model IDs
print("Available DIAL models for your API key:")
for model in response.get("data", []):
    print(model["id"])
