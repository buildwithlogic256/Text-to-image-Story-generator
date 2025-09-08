from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from transformers import pipeline
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize Hugging Face pipelines
text_generator = pipeline('text-generation', model='gpt2')
image_generator = pipeline('image-to-text', model='nlpconnect/vit-gpt2-image-captioning')

class StoryGenerator:
    def __init__(self):
        self.token = os.getenv("HUGGINGFACE_API_KEY")
        if not self.token:
            raise ValueError("HUGGINGFACE_API_KEY not found in .env file")
        
    def generate_story(self, idea, genre="fantasy", tone="adventurous"):
        try:
            # Generate story using Hugging Face
            prompt = f"Write a {genre} story about {idea} with a {tone} tone:"
            result = text_generator(prompt, max_length=1000, num_return_sequences=1)[0]['generated_text']
            
            # Format the response
            scenes = self._format_story(result)
            return {"title": f"Story about {idea}", "scenes": scenes}
        except Exception as e:
            print(f"Error generating story: {e}")
            return self._generate_demo_story(idea)
    
    def _format_story(self, text):
        # Split text into scenes
        paragraphs = text.split('\n\n')
        scenes = []
        
        for i, para in enumerate(paragraphs[:5], 1):
            scenes.append({
                "scene_number": i,
                "title": f"Scene {i}",
                "text": para.strip(),
                "image_prompt": f"A scene showing {para[:100]}..."
            })
        
        return scenes
    
    def _generate_demo_story(self, idea):
        return {
            "title": "Demo Story",
            "scenes": [
                {
                    "scene_number": 1,
                    "title": "Beginning",
                    "text": f"This is a demo story about {idea}.",
                    "image_prompt": f"An illustration of {idea}"
                }
            ]
        }

story_generator = StoryGenerator()

@app.route('/api/generate-story', methods=['POST'])
def generate_story():
    try:
        data = request.json
        idea = data.get('idea', '').strip()
        genre = data.get('genre', 'fantasy')
        tone = data.get('tone', 'adventurous')
        
        if not idea:
            return jsonify({'error': 'Story idea is required'}), 400
        
        story_data = story_generator.generate_story(idea, genre, tone)
        return jsonify(story_data)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'message': 'Story Generator API is running'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
