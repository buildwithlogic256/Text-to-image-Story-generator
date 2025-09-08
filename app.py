from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Create temp_images directory if it doesn't exist
if not os.path.exists('temp_images'):
    os.makedirs('temp_images')

class StoryGenerator:
    def __init__(self):
        """Initialize story generator in demo mode"""
        self.image_selector = ImageSelector()
        print("Running in demo mode - using pre-generated stories and images")
    
    def generate_story(self, idea, genre="fantasy", tone="adventurous", audience="general", art_style="realistic"):
        """Generate a demo story (no API required)"""
        # Create a demo story based on the user's idea
        demo_story = {
            "title": f"The Tale of {idea}",
            "genre": genre,
            "theme": f"An {tone} story about {idea}",
            "scenes": [
                {
                    "scene_number": 1,
                    "title": "The Beginning",
                    "text": f"In a {genre} world, our story begins with {idea}. The atmosphere was filled with {tone} energy as the adventure was about to unfold. The {audience} audience would soon discover an incredible tale.",
                    "image_prompt": f"A {art_style} scene showing {idea} in a {genre} setting"
                },
                {
                    "scene_number": 2,
                    "title": "The Discovery",
                    "text": f"As the story progressed, new elements of {idea} came to light. Each moment brought fresh surprises and unexpected turns. The {tone} nature of the tale kept everyone engaged.",
                    "image_prompt": f"A {art_style} illustration of the discovery moment related to {idea}"
                },
                {
                    "scene_number": 3,
                    "title": "The Challenge",
                    "text": f"Suddenly, a great challenge appeared. The world of {idea} faced its greatest test yet. The {tone} atmosphere intensified as the stakes grew higher.",
                    "image_prompt": f"A dramatic {art_style} scene showing the challenge in {idea}"
                },
                {
                    "scene_number": 4,
                    "title": "The Climax",
                    "text": f"Everything came to a head in an explosive moment. The true nature of {idea} was revealed. The {audience} watched in amazement as events unfolded.",
                    "image_prompt": f"An intense {art_style} illustration of the climactic moment in {idea}"
                },
                {
                    "scene_number": 5,
                    "title": "The Resolution",
                    "text": f"Finally, everything came together. The story of {idea} reached its natural conclusion. The {tone} journey had transformed everyone involved.",
                    "image_prompt": f"A satisfying {art_style} conclusion scene for {idea}"
                }
            ]
        }
        return demo_story
        
        # Since we're running in demo mode, we'll return the demo story
        return demo_story
    
    def generate_demo_story(self, idea, genre="fantasy", tone="adventurous", audience="general", art_style="realistic"):
        """Generate a fallback demo story"""
        return {
            "title": f"A Simple Tale of {idea}",
            "genre": genre,
            "theme": f"A {tone} story",
            "scenes": [
                {
                    "scene_number": 1,
                    "title": "Once Upon a Time",
                    "text": f"In a world of {genre}, there was {idea}. The story begins to unfold.",
                    "image_prompt": f"A simple {art_style} scene of {idea}"
                },
                {
                    "scene_number": 2,
                    "title": "And Then...",
                    "text": f"Something interesting happened with {idea}, leading to new discoveries.",
                    "image_prompt": f"A {art_style} illustration of {idea} in action"
                },
                {
                    "scene_number": 3,
                    "title": "The Plot Thickens",
                    "text": f"The situation with {idea} became more complex and intriguing.",
                    "image_prompt": f"A detailed {art_style} scene focused on {idea}"
                }
            ]
        }
    
    def generate_image(self, prompt, art_style="realistic"):
        """Generate an image using DALL-E"""
        
        # Create a more detailed and specific prompt
        enhanced_prompt = f"""Create a {art_style} style illustration for this specific scene. Focus on these exact elements:

        SUBJECT: {prompt}

        Technical Requirements:
        1. Style: {art_style}
        2. Quality: Ultra-detailed, professional grade
        3. Composition: 
           - Clear focal point
           - Rule of thirds
           - Balanced visual hierarchy
           - Dynamic perspective
        
        Visual Elements:
        - Main focus must be exactly as described in the scene
        - Lighting that enhances the mood and atmosphere
        - Rich, appropriate color palette
        - Detailed textures and materials
        - Environmentally appropriate background
        """
        
        try:
            # Generate image using DALL-E
            response = self.client.images.generate(
                model="dall-e-3",
                prompt=enhanced_prompt,
                size="1024x1024",
                quality="standard",
                n=1
            )
            
            # Get the image URL from the response
            image_url = response.data[0].url
            
            try:
                # Download and save the image locally
                img_response = requests.get(image_url)
                if img_response.status_code == 200:
                    # Create unique filename
                    import uuid
                    temp_path = os.path.join('temp_images', f"{uuid.uuid4()}.png")
                    
                    # Save the image
                    with open(temp_path, "wb") as f:
                        f.write(img_response.content)
                    
                    # Return local path
                    return f"/static/{os.path.basename(temp_path)}"
                else:
                    print(f"Failed to download image: {img_response.status_code}")
                    return image_url  # Fall back to direct URL if download fails
            except Exception as e:
                print(f"Error saving image locally: {e}")
                return image_url  # Fall back to direct URL if save fails
            
        except Exception as e:
            print(f"Error generating image: {e}")
            # Return demo image when API fails
            return self.get_demo_image(prompt, art_style)
            
        except Exception as e:
            print(f"Error generating image: {e}")
            # Return demo image when API fails
            return self.get_demo_image(prompt, art_style)
    
    def get_demo_image(self, prompt, art_style="realistic"):
        """Get a demo image based on the prompt"""
        # Use the scene-specific image selection for better relevance
        return self.image_selector.get_scene_specific_image(prompt, "fantasy", "default")
    

story_generator = StoryGenerator()

@app.route('/api/generate-story', methods=['POST'])
def generate_story():
    """Generate a complete story with images"""
    try:
        data = request.json
        idea = data.get('idea', '').strip()
        genre = data.get('genre', 'fantasy')
        tone = data.get('tone', 'adventurous')
        audience = data.get('audience', 'general')
        art_style = data.get('art_style', 'realistic')
        
        if not idea:
            return jsonify({'error': 'Story idea is required'}), 400
            
        # We're always in demo mode now
        pass
        
        # Generate the story structure
        story_data = story_generator.generate_story(idea, genre, tone, audience, art_style)
        
        if not story_data or not isinstance(story_data, dict) or 'scenes' not in story_data:
            return jsonify({'error': 'Failed to generate a valid story structure'}), 500
        
        # Generate images for each scene
        for scene in story_data['scenes']:
            try:
                image_url = story_generator.generate_image(scene['image_prompt'], art_style)
                if not image_url:
                    raise ValueError("Failed to generate image")
                scene['image_url'] = image_url
            except Exception as img_error:
                print(f"Error generating image for scene {scene.get('scene_number')}: {img_error}")
                # Try one more time with a simplified prompt
                try:
                    simplified_prompt = f"Create a {art_style} style image of: {scene['title']}"
                    image_url = story_generator.generate_image(simplified_prompt, art_style)
                    scene['image_url'] = image_url if image_url else None
                except:
                    scene['image_url'] = None
        
        return jsonify(story_data)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/regenerate-scene', methods=['POST'])
def regenerate_scene():
    """Regenerate a specific scene or its image"""
    try:
        data = request.json
        scene_text = data.get('scene_text', '')
        image_prompt = data.get('image_prompt', '')
        art_style = data.get('art_style', 'realistic')
        regenerate_type = data.get('type', 'both')  # 'text', 'image', or 'both'
        
        result = {}
        
        if regenerate_type in ['text', 'both']:
            try:
                # Try to regenerate text with OpenAI
                prompt = f"Rewrite this scene to be more engaging and detailed: {scene_text}"
                response = story_generator.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are a creative writer who improves and enhances story scenes."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7,
                    max_tokens=500
                )
                result['new_text'] = response.choices[0].message.content
            except Exception as e:
                # Fallback: Enhance the text without API
                words = scene_text.split()
                if len(words) > 10:
                    # Add some descriptive elements
                    enhanced_text = scene_text.replace(".", ".\n").replace("!", "!\n")
                    result['new_text'] = enhanced_text
                else:
                    result['new_text'] = scene_text
        
        if regenerate_type in ['image', 'both']:
            try:
                # Try to generate a new image
                image_url = story_generator.generate_image(image_prompt, art_style)
                result['new_image_url'] = image_url
            except Exception as e:
                # Fallback: Use demo image based on the prompt
                result['new_image_url'] = story_generator.get_demo_image(image_prompt, art_style)
        
        if not result:
            return jsonify({'error': 'No changes were made'}), 400
            
        return jsonify(result)
        
    except Exception as e:
        print(f"Error in regenerate_scene: {str(e)}")
        return jsonify({
            'error': 'Failed to regenerate scene. Using fallback options.',
            'details': str(e)
        }), 500

@app.route('/api/export-pdf', methods=['POST'])
def export_pdf():
    """Export story as PDF"""
    try:
        data = request.json
        story_data = data.get('story')
        
        if not story_data:
            return jsonify({'error': 'Story data is required'}), 400
        
        # Create PDF with custom styling
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(
            buffer,
            pagesize=letter,
            topMargin=72,
            bottomMargin=72,
            leftMargin=72,
            rightMargin=72
        )
        styles = getSampleStyleSheet()
        
        # Create custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=32,
            spaceAfter=30,
            alignment=1,  # Center
            textColor='#2C3E50',
            fontName='Helvetica-Bold'
        )
        
        scene_title_style = ParagraphStyle(
            'SceneTitle',
            parent=styles['Heading2'],
            fontSize=24,
            spaceBefore=30,
            spaceAfter=20,
            textColor='#34495E',
            fontName='Helvetica-Bold'
        )
        
        scene_text_style = ParagraphStyle(
            'SceneText',
            parent=styles['Normal'],
            fontSize=12,
            leading=16,
            spaceBefore=12,
            spaceAfter=12,
            textColor='#2C3E50',
            fontName='Helvetica'
        )
        
        story = []
        
        # Add cover page
        story.append(Paragraph(story_data['title'], title_style))
        story.append(Spacer(1, 40))
        
        # Add metadata
        if 'genre' in story_data:
            meta_style = ParagraphStyle(
                'MetaStyle',
                parent=styles['Normal'],
                fontSize=14,
                textColor='#7F8C8D',
                alignment=1
            )
            story.append(Paragraph(f"Genre: {story_data['genre'].title()}", meta_style))
            story.append(Spacer(1, 10))
        
        story.append(Paragraph("Generated with AI Storyteller", meta_style))
        story.append(Spacer(1, 60))
        
        # Add each scene with improved formatting
        for scene in story_data['scenes']:
            # Scene header with number and title
            scene_header = f"Scene {scene['scene_number']}: {scene['title']}"
            story.append(Paragraph(scene_header, scene_title_style))
            
            # Scene text with better formatting
            paragraphs = scene['text'].split('\n\n')
            for p in paragraphs:
                if p.strip():
                    story.append(Paragraph(p.strip(), scene_text_style))
            
            # Add image if available
            if 'image_url' in scene:
                try:
                    # Download and add the image
                    import requests
                    img_response = requests.get(scene['image_url'])
                    if img_response.status_code == 200:
                        img_temp = tempfile.NamedTemporaryFile(delete=False, suffix='.jpg')
                        img_temp.write(img_response.content)
                        img_temp.close()
                        
                        # Add image with proper sizing and spacing
                        img = Image.open(img_temp.name)
                        aspect = img.height / img.width
                        img_width = 400  # Fixed width in points
                        img_height = img_width * aspect
                        
                        story.append(Spacer(1, 20))
                        story.append(RLImage(img_temp.name, width=img_width, height=img_height))
                        story.append(Spacer(1, 20))
                        
                        # Clean up
                        os.unlink(img_temp.name)
                except Exception as e:
                    print(f"Error adding image to PDF: {e}")
            
            # Add page break between scenes
            story.append(PageBreak())
        
        doc.build(story)
        buffer.seek(0)
        
        return send_file(
            buffer,
            as_attachment=True,
            download_name=f"{story_data['title'].replace(' ', '_')}.pdf",
            mimetype='application/pdf'
        )
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/ask', methods=['POST'])
def ask_question():
    """Ask a question and get both text response and related image"""
    try:
        data = request.json
        question = data.get('question', '')
        
        if not question:
            return jsonify({'error': 'Question is required'}), 400
            
        # Get text response from GPT
        try:
            response = story_generator.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant who gives clear, informative answers. Also provide a brief, clear image prompt that visualizes the key concept of your answer."},
                    {"role": "user", "content": question}
                ],
                temperature=0.7,
                max_tokens=500
            )
            
            answer = response.choices[0].message.content
            
            # Split the response into answer and image prompt
            parts = answer.split("\n\nImage prompt:", 1)
            text_response = parts[0].strip()
            image_prompt = parts[1].strip() if len(parts) > 1 else text_response
            
            # Generate image
            image_url = story_generator.generate_image(image_prompt)
            
            return jsonify({
                'answer': text_response,
                'image_url': image_url
            })
            
        except Exception as e:
            print(f"Error in ask_question: {str(e)}")
            return jsonify({
                'error': 'Failed to generate response',
                'details': str(e)
            }), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/share', methods=['POST'])
def share_story():
    """Create a shareable link for the story"""
    try:
        data = request.json
        story_data = data.get('story')
        
        if not story_data:
            return jsonify({'error': 'Story data is required'}), 400
        
        # Generate a unique ID for the story
        import uuid
        story_id = str(uuid.uuid4())
        
        # Store the story data (in a real app, this would go to a database)
        # For now, we'll store it in memory (note: this is temporary and will be lost on server restart)
        if not hasattr(app, 'shared_stories'):
            app.shared_stories = {}
        app.shared_stories[story_id] = story_data
        
        # Create the shareable URL
        share_url = f"{request.host_url}story/{story_id}"
        
        return jsonify({
            'share_url': share_url,
            'story_id': story_id
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/story/<story_id>')
def view_shared_story(story_id):
    """Retrieve a shared story"""
    try:
        if not hasattr(app, 'shared_stories'):
            return jsonify({'error': 'Story not found'}), 404
            
        story_data = app.shared_stories.get(story_id)
        if not story_data:
            return jsonify({'error': 'Story not found'}), 404
            
        return jsonify(story_data)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/test-openai', methods=['GET'])
def test_openai():
    """Test OpenAI API connection"""
    try:
        # Try to create a simple completion
        response = story_generator.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Hello, this is a test."}],
            max_tokens=10
        )
        return jsonify({
            'status': 'success',
            'message': 'OpenAI API is working correctly',
            'api_response': response.choices[0].message.content
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'OpenAI API error: {str(e)}'
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'AI Storyteller API is running'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
    