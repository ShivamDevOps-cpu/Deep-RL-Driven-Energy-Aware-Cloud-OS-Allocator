import sys
import subprocess
import os

def main():
    """Entry point to run the Streamlit app."""
    print("Starting Adaptive AI-Driven Memory Allocation Simulator...")
    app_path = os.path.join(os.path.dirname(__file__), "frontend", "app.py")
    subprocess.run([sys.executable, "-m", "streamlit", "run", app_path])

if __name__ == "__main__":
    main()
