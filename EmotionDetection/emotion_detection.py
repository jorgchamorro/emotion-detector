import json
import requests


def find_dominant_emotion(response_json: dict):
    emotions_dictionary = response_json['emotionPredictions'][0]['emotion']
    dominant_emotion = max(emotions_dictionary, key=emotions_dictionary.get)
    return {
        'anger': emotions_dictionary.get('anger'),
        'disgust': emotions_dictionary.get('disgust'),
        'fear': emotions_dictionary.get('fear'),
        'joy': emotions_dictionary.get('joy'),
        'sadness': emotions_dictionary.get('sadness'),
        'dominant_emotion': dominant_emotion
        }


def emotion_detector(text_to_analyze: str) -> dict:
    url = "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    json_data = {"raw_document": {"text": text_to_analyze}}
    r = requests.post(url, headers=headers, json=json_data)
    if r.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }
    r_json = json.loads(r.text)
    dominant = find_dominant_emotion(r_json)
    return dominant
