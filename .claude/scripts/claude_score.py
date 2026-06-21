import json
import os
import glob

def calculate_score():
    score = 100
    if not os.path.exists('.claude/agents'):
        score -= 20
    if not os.path.exists('.claude/settings.json'):
        score -= 20
        
    agents = glob.glob('.claude/agents/*.md')
    if not agents:
        score -= 10
        
    print(f"Claude Customization Score: {score}/100")

if __name__ == "__main__":
    calculate_score()
