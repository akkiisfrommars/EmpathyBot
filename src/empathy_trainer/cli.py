import os
import json
from src.empathy_trainer.core import EmpathyTrainer

def display_scenario(scenario):
    print("\n--- Scenario ---")
    print(f"Participants: {', '.join(scenario['participants'])}")
    print("Dialogue:")
    for turn in scenario['dialogue']:
        print(f"  {turn['speaker']}: {turn['line']}")
    print("----------------")

def run_training_session():
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("Error: OPENAI_API_KEY environment variable not set.")
        print("Please set the environment variable and try again.")
        return

    trainer = EmpathyTrainer(api_key)
    print("Welcome to the AI Empathy Trainer!")

    while True:
        topic = input("Enter a topic for the scenario (e.g., work, relationships, general) or 'quit' to exit: ").strip()
        if topic.lower() == 'quit':
            break

        print(f"Generating a scenario about '{topic}'...")
        scenario = trainer.generate_scenario(topic)

        if not scenario:
            print("Could not generate scenario. Please try again.")
            continue

        display_scenario(scenario)

        user_response = input("Your response: ").strip()

        if not user_response:
            print("No response entered. Skipping analysis.")
            continue

        print("Analyzing your response...")
        analysis = trainer.analyze_response(scenario, user_response)
        print(f"\nAnalysis: Score - {analysis['score']}/5. {analysis['explanation']}")

        if analysis['score'] < 4:
            print("Getting suggestions for improvement...")
            suggestions = trainer.get_suggestions(scenario, user_response, analysis)
            if suggestions['suggestions']:
                print("\nSuggestions for a more empathetic response:")
                for i, suggestion in enumerate(suggestions['suggestions']):
                    print(f"  {i+1}. {suggestion}")
            else:
                print("No specific suggestions available at this time.")
        else:
            print("Great response! You showed good empathy.")

        another = input("\nDo you want to try another scenario? (yes/no): ").strip().lower()
        if another != 'yes':
            break

    print("Thank you for using the AI Empathy Trainer. Goodbye!")
