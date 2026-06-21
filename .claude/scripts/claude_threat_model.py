import os
import json
import glob

def scan_threats():
    threats = []
    
    # Check agents for bypassPermissions + Bash
    for agent_file in glob.glob('.claude/agents/*.md'):
        try:
            with open(agent_file, 'r', encoding='utf-8') as f:
                content = f.read()
                if 'permissionMode: bypassPermissions' in content and 'Bash' in content:
                    threats.append(f"High Threat: {agent_file} uses bypassPermissions with Bash tool.")
        except Exception as e:
            threats.append(f"Error reading {agent_file}: {e}")
                
    # Check settings.json for global * hooks
    if os.path.exists('.claude/settings.json'):
        try:
            with open('.claude/settings.json', 'r', encoding='utf-8') as f:
                settings = json.load(f)
                hooks = settings.get('hooks', {})
                for hook_type, hook_list in hooks.items():
                    for hook in hook_list:
                        if hook.get('matcher') == '*':
                            threats.append(f"Warning: Global '*' matcher used in {hook_type} hook.")
        except Exception as e:
            threats.append(f"Error reading settings.json: {e}")
                        
    for threat in threats:
        print(threat)
        
    if not threats:
        print("No threats detected.")

if __name__ == "__main__":
    scan_threats()
