import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Print environment details
print("==== Environment Check ====")
print(f"Current working directory: {os.getcwd()}")
print(f".env file exists: {os.path.exists('.env')}")
print(f"API Key: {os.getenv('OPENAI_API_KEY')}")
print(f"API Key length: {len(os.getenv('OPENAI_API_KEY') or '')}")
print("==========================")

# Try to initialize OpenAI client
try:
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    print("\nTrying simple API call...")
    models = client.models.list()
    print("✅ OpenAI client initialized successfully!")
    print("Available models:", [model.id for model in models.data[:3]])
except Exception as e:
    print("\n❌ Error initializing OpenAI client:")
    print(str(e))
