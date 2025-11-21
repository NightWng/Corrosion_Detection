from fastapi import FastAPI, File, UploadFile, Response
from ultralytics import YOLO
import shutil
import os
from PIL import Image
import io
from contextlib import asynccontextmanager

# Define a dictionary to hold our model
ml_models = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    # This code runs on startup
    print("INFO:     Server starting up...")
    print("INFO:     Attempting to load YOLO model...")
    try:
        # Use the correct path to your model
        model_path = 'runs/detect/yolov8n_corrodetect/weights/best.pt'
        ml_models["yolo_model"] = YOLO(model_path)
        print("INFO:     YOLO model loaded successfully!")
    except Exception as e:
        print(f"ERROR:    Could not load YOLO model. Error: {e}")
    
    yield
    
    # This code runs on shutdown
    print("INFO:     Server shutting down...")
    ml_models.clear()

# Initialize the FastAPI app with the lifespan event handler
app = FastAPI(title="Pipeline Anomaly Detection API", lifespan=lifespan)

@app.post("/detect_anomalies/")
async def detect_anomalies(file: UploadFile = File(...)):
    """
    Accepts an image file, runs object detection, and returns the annotated image.
    """
    if "yolo_model" not in ml_models:
        return {"error": "Model is not loaded. Please check server logs."}

    # Read image content
    contents = await file.read()
    
    # Run detection on the image in memory
    results = ml_models["yolo_model"](Image.open(io.BytesIO(contents)))
    
    # Get the numpy array of the annotated image
    result_plot = results[0].plot() 
    
    # Convert numpy array back to an image
    annotated_image = Image.fromarray(result_plot)
    
    # Save the annotated image to a byte stream
    img_byte_arr = io.BytesIO()
    annotated_image.save(img_byte_arr, format='JPEG')
    img_byte_arr = img_byte_arr.getvalue()
    
    # Return the image directly in the response
    return Response(content=img_byte_arr, media_type="image/jpeg")

@app.get("/")
def read_root():
    return {"Hello": "This is the Pipeline Anomaly Detection API."}