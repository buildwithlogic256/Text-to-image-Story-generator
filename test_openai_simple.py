from openai import OpenAI

def test_openai():
    try:
        # Initialize the client with API key
        client = OpenAI(api_key="sk-1234567890abcdef1234567890abcdef12345678")
        
        # Test simple completion
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": "Say 'Hello, testing!' if you can read this."}
            ],
            max_tokens=20
        )
        
        print("Response:", response.choices[0].message.content)
        return True
        
    except Exception as e:
        print("Error occurred:", str(e))
        return False

def test_image_generation():
    try:
        # Initialize the client with API key
        client = OpenAI(api_key="sk-1234567890abcdef1234567890abcdef12345678")
        
        # Test image generation
        response = client.images.generate(
            model="dall-e-3",
            prompt="A simple blue circle",
            n=1,
            size="1024x1024"
        )
        
        print("Image URL:", response.data[0].url)
        return True
        
    except Exception as e:
        print("Error occurred:", str(e))
        return False

if __name__ == "__main__":
    print("\nTesting Text Generation:")
    text_result = test_openai()
    
    print("\nTesting Image Generation:")
    image_result = test_image_generation()
    
    if text_result and image_result:
        print("\nAll tests passed! API key is working correctly.")
    else:
        print("\nSome tests failed. Please check the error messages above.")
