"""
Final Project - Flask Server File
"""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector


app = Flask("Emotion Detector")

@app.route("/emotionDetector")
def emotion_detector_route():
    """
    Detects the emotion ratings and returns a score dictionary with the dominant emotion
    """
    text_to_analyze = request.args.get('text_to_analyze')
    r = emotion_detector(text_to_analyze)
    if r['dominant_emotion'] is None:
        return "Invalid text! Please try again!"
    return r

@app.route("/")
def render_index_page():
    """
    render index page with template
    """
    return render_template('/oaqjp-final-project-emb-ai/templates/index.html')


if __name__ == '__main__':
    app.run(port=5000)
