import os
import subprocess

def check_drift():
    # Simple check for changes in .claude/
    try:
        result = subprocess.run(['git', 'status', '--porcelain', '.claude/'], capture_output=True, text=True)
        if result.stdout.strip():
            print("Drift detected in .claude/ configuration:")
            print(result.stdout)
        else:
            print("No drift detected.")
    except Exception as e:
        print(f"Error checking drift: {e}")

if __name__ == "__main__":
    check_drift()
