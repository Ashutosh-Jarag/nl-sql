import os
from dotenv import load_dotenv

# Use override to make sure it replaces any existing var
load_dotenv(override=True)

api_key = os.getenv("GOOGLE_API_KEY")

print(api_key)
