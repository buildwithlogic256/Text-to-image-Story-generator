import requests
import json

BASE_URL = 'http://127.0.0.1:5000'

def test_health():
    print("\nTesting Health Check Endpoint...")
    try:
        response = requests.get(f'{BASE_URL}/api/health')
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_generate_story():
    print("\nTesting Story Generation Endpoint...")
    payload = {
        "idea": "A robot finds a flower",
        "genre": "sci-fi",
        "tone": "adventurous",
        "audience": "general",
        "art_style": "realistic"
    }
    try:
        response = requests.post(f'{BASE_URL}/api/generate-story', json=payload)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            story = response.json()
            print("\nGenerated Story Structure:")
            print(f"Title: {story.get('title', 'No title')}")
            print(f"Number of scenes: {len(story.get('scenes', []))}")
            for i, scene in enumerate(story.get('scenes', []), 1):
                print(f"\nScene {i}:")
                print(f"Title: {scene.get('title', 'No title')}")
                print(f"Has text: {'Yes' if scene.get('text') else 'No'}")
                print(f"Has image URL: {'Yes' if scene.get('image_url') else 'No'}")
            return True
        else:
            print(f"Error: {response.json()}")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_regenerate_scene():
    print("\nTesting Scene Regeneration Endpoint...")
    payload = {
        "scene_text": "A robot discovered a beautiful flower in the ruins.",
        "image_prompt": "A rusty robot finding a colorful flower in post-apocalyptic ruins",
        "art_style": "realistic",
        "type": "both"
    }
    try:
        response = requests.post(f'{BASE_URL}/api/regenerate-scene', json=payload)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print("\nRegenerated Content:")
            print(f"New text generated: {'Yes' if result.get('new_text') else 'No'}")
            print(f"New image generated: {'Yes' if result.get('new_image_url') else 'No'}")
            return True
        else:
            print(f"Error: {response.json()}")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    print("Testing AI Storyteller API...")
    
    tests = [
        ("Health Check", test_health),
        ("Story Generation", test_generate_story),
        ("Scene Regeneration", test_regenerate_scene)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n{'='*50}")
        print(f"Running {test_name} test...")
        success = test_func()
        results.append((test_name, success))
        print(f"{'='*50}")
    
    print("\nTest Summary:")
    print("="*50)
    for test_name, success in results:
        status = "✅ PASSED" if success else "❌ FAILED"
        print(f"{test_name}: {status}")
    print("="*50)

if __name__ == "__main__":
    main()
