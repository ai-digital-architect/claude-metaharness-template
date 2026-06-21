import os
import json
import glob
import re

def analyze_genome():
    agents = glob.glob('.claude/agents/*.md')
    skills = glob.glob('.claude/skills/*/SKILL.md')
    plugins = glob.glob('.claude/plugins/*')
    
    settings = {}
    if os.path.exists('.claude/settings.json'):
        with open('.claude/settings.json', 'r') as f:
            try:
                settings = json.load(f)
            except json.JSONDecodeError:
                pass
            
    hooks = settings.get('hooks', {})
    
    genome = {
        'agents': agents,
        'skills': skills,
        'plugins': plugins,
        'hooks': hooks
    }
    
    print(json.dumps(genome, indent=2))

if __name__ == "__main__":
    analyze_genome()
