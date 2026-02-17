# streaming_response.py
from google import genai

# HARD-CODED API KEY (for testing only, avoid in production)
API_KEY = "YOUR_API_KEY_HERE"

# Initialize client
client = genai.Client(api_key=API_KEY)

def stream_gemini(prompt: str):
    """
    Streams text response from Gemini model in real time.
    """
    # Start streaming from the model
    stream = client.models.generate_content_stream(
        model="gemini-2.5-flash",     # Choose a current model (update as needed)
        contents=[prompt]
    )

    print("Streaming response:\n----------------")
    for chunk in stream:
        # Each chunk may contain partial text
        if hasattr(chunk, "text") and chunk.text:
            print(chunk.text, end="", flush=True)
    print("\n\nDone.")

if __name__ == "__main__":
    user_prompt = "Explain how streaming APIs work."
    stream_gemini(user_prompt)

//pip install google-genai
