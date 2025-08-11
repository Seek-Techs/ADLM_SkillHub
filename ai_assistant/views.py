from rest_framework.decorators import api_view
from rest_framework.response import Response
from transformers import pipeline
from .recommendations import get_recommendations

# Load pre-trained model for zero-shot classification
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

# Load career tips
with open('data/career_tips.txt', 'r') as file:
    tips = [line.strip() for line in file if line.strip()]

@api_view(['GET'])
def chatbot_response(request):
    user_input = request.query_params.get('query', '').lower()
    if user_input:
        result = classifier(user_input, candidate_labels=["career advice", "other"])
        if result['labels'][0] == "career advice" and tips:
            response = tips[0]
        else:
            response = "Sorry, I can only help with career tips right now!"
    else:
        response = "Please provide a query!"
    return Response({"response": response})

from .recommendations import get_recommendations

@api_view(['GET'])
def recommendation_response(request):
    user_id = request.query_params.get('user_id', 1)  # Default to user 1
    recs = get_recommendations(int(user_id))
    return Response({"recommendations": recs})