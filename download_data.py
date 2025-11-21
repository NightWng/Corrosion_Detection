import os
from roboflow import Roboflow
from dotenv import load_dotenv

# Load the environment variables from the .env file
load_dotenv()

# Securely get the API key from the environment variables
# os.getenv() returns None if the key is not found, preventing errors
api_key = os.getenv("ROBOFLOW_API_KEY")

if not api_key:
    raise ValueError("Roboflow API key not found. Make sure you have set it in a .env file.")

# Proceed with your code as before
rf = Roboflow(api_key=api_key)
project = rf.workspace("corrodetect").project("corrodetect")
version = project.version(1)
dataset = version.download("yolov8")

print("Dataset downloaded successfully.")