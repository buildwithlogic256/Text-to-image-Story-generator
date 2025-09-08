from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

class StoryGenerator:
    def __init__(self):
        print("Running in simple demo mode")
    
    def generate_story(self, idea, genre="fantasy", tone="adventurous", audience="general", art_style="realistic"):
        """Generate a quick demo story"""
        story = {
            "title": f"The Story of {idea}",
            "genre": genre,
            "theme": f"A {tone} tale",
            "scenes": [
                {
                    "scene_number": 1,
                    "title": "Beginning",
                    "text": f"Once upon a time, there was {idea}. It was a {tone} adventure in a {genre} world.",
                    "image_prompt": "A peaceful scene",
                    "image_url": "/static/demo1.jpg"
                },
                {
                    "scene_number": 2,
                    "title": "Middle",
                    "text": f"The story of {idea} became more interesting. Everyone was amazed.",
                    "image_prompt": "An exciting moment",
                    "image_url": "/static/demo2.jpg"
                },
                {
                    "scene_number": 3,
                    "title": "End",
                    "text": f"Finally, {idea} reached a satisfying conclusion. The end.",
                    "image_prompt": "A happy ending",
                    "image_url": "/static/demo3.jpg"
                }
            ]
        }
        return story

story_generator = StoryGenerator()

@app.route('/api/generate-story', methods=['POST'])
def generate_story():
    """Generate a demo story"""
    try:
        data = request.json
        idea = data.get('idea', '').strip()
        genre = data.get('genre', 'fantasy')
        tone = data.get('tone', 'adventurous')
        audience = data.get('audience', 'general')
        art_style = data.get('art_style', 'realistic')
        
        if not idea:
            return jsonify({'error': 'Story idea is required'}), 400
            
        story_data = story_generator.generate_story(idea, genre, tone, audience, art_style)
        return jsonify(story_data)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'Demo Story Server is running'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
