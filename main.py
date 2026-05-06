import time
import os
import subprocess
# List of Python scripts to be executed in order
scripts = [
    "generate_video.py",
    "upload.py",
    # "facebook.py"
]

# Change to the root directory before running the scripts
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # Set current working directory to the root of the project

# Execute each script in order with a 5-second delay between each execution
for script in scripts:
    result = subprocess.run(["python3", "scripts/" + script], capture_output=True, text=True)
    print(f"Executing {script}")
    print(result.stdout)
    if result.returncode != 0:
        print(f"Error in {script}: {result.stderr}")
        break
    time.sleep(5)  # Add a 5-second delay