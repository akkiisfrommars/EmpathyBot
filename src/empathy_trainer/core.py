import random
import openai

class EmpathyTrainer:
    def __init__(self, api_key):
        openai.api_key = api_key

    def generate_scenario(self, topic="general"):
        prompt = f"""Generate a short, realistic text conversation scenario about {topic}. The conversation should have a clear emotional undertone (e.g., frustration, excitement, sadness, confusion, happiness). Include at least two turns of dialogue. The output should be a JSON object with 'participants' (a list of names) and 'dialogue' (a list of dictionaries, each with 'speaker' and 'line').

Example format:
{{
  "participants": ["Alice", "Bob"],
  "dialogue": [
    {{"speaker": "Alice", "line": "Hey, did you see that email?"}},
    {{"speaker": "Bob", "line": "Yeah, I'm not sure what to make of it. It sounds a bit harsh."}}
  ]
}}
"""
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that generates conversational scenarios."}, 
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300,
                temperature=0.7
            )
            scenario_text = response.choices[0].message.content.strip()
            import json
            return json.loads(scenario_text)
        except Exception as e:
            print(f"Error generating scenario: {e}")
            return None

    def analyze_response(self, scenario, user_response):
        prompt = f"""Analyze the following user response in the context of a conversation scenario. The scenario is: {scenario['participants']} said: {scenario['dialogue']}. The user's response is: '{user_response}'.

Evaluate the empathy and emotional intelligence of the user's response. Consider if it acknowledges the emotions implied in the scenario, offers support, or escalates negativity. Provide a score from 1 to 5 (1 being very unempathetic, 5 being very empathetic) and a brief explanation.

Output format:
{{
  "score": int,
  "explanation": "string"
}}
"""
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an AI assistant that evaluates empathy in text responses."}, 
                    {"role": "user", "content": prompt}
                ],
                max_tokens=200,
                temperature=0.5
            )
            analysis_text = response.choices[0].message.content.strip()
            import json
            return json.loads(analysis_text)
        except Exception as e:
            print(f"Error analyzing response: {e}")
            return {"score": 0, "explanation": "Analysis failed."}

    def get_suggestions(self, scenario, user_response, analysis):
        prompt = f"""Given a conversation scenario: {scenario['participants']} said: {scenario['dialogue']}, and a user response: '{user_response}', which received an empathy score of {analysis['score']} with the explanation: '{analysis['explanation']}'.

Provide constructive suggestions on how the user could have responded more empathetically. Focus on specific communication techniques or phrases they could have used.

Output format:
{{
  "suggestions": ["string", "string", ...]
}}
"""
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an AI assistant providing communication improvement suggestions."}, 
                    {"role": "user", "content": prompt}
                ],
                max_tokens=200,
                temperature=0.6
            )
            suggestions_text = response.choices[0].message.content.strip()
            import json
            return json.loads(suggestions_text)
        except Exception as e:
            print(f"Error getting suggestions: {e}")
            return {"suggestions": []}
