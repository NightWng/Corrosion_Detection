import mlflow
from ultralytics import YOLO # open source family of AI models and open source framework built on (You Only Look Once) architecture
from ultralytics import settings # Import the settings object
import os

# --- Disable the automatic MLflow logger from Ultralytics ---
# This is the crucial step to prevent conflicts with our manual logging.
settings.update({'mlflow': False})

# --- MLflow Configuration ---
# Set the experiment name. If it doesn't exist, MLflow creates it.
mlflow.set_experiment("Pipeline Corrosion Detection")

# Define the parameters for this training run
# This makes it easy to change settings and track them
train_params = {
    "model_name": 'yolov8n.pt',
    "data_path": 'corrodetect-1/data.yaml',
    "epochs": 50, # (hyperparameter) Number of complete passeses through the training dataset to update internal parameters and improve performance over time
    "imgsz": 640 # Size to whicn input images are resized for training
}

# --- Start the MLflow Run ---
# This creates a new run in the UI, and everything inside this 'with' block gets logged.
with mlflow.start_run():
    print("Starting MLflow run...")

    # Log the parameters so you know the exact settings for this run
    mlflow.log_params(train_params)
    print("Logged Parameters:", train_params)

    # Load a pre-trained YOLO model
    model = YOLO(train_params['model_name'])

    # Train the model using the defined parameters
    results = model.train(
        data=train_params['data_path'],
        epochs=train_params['epochs'],
        imgsz=train_params['imgsz'],
        name='yolov8n_corrodetect'  # Keep a consistent run name for YOLO output
    )

    # --- Log the Results (Metrics) ---
    # The 'results' object contains the final metrics. We log the key ones.
    final_metrics = {
        "mAP50-95": results.box.map,    # Mean Average Precision (IoU=0.50:0.95)
        "mAP50": results.box.map50,     # Mean Average Precision (IoU=0.50)
        "precision": results.box.p[0],  # Precision for the first class
        "recall": results.box.r[0]      # Recall for the first class
    }
    mlflow.log_metrics(final_metrics)
    print("Logged Metrics:", final_metrics)

    # --- Log the Trained Model (Artifacts) ---
    # Find the path to the best trained model
    run_folder = results.save_dir
    best_model_path = os.path.join(run_folder, 'weights/best.pt')

    # Log the 'best.pt' file as an artifact
    if os.path.exists(best_model_path):
        mlflow.log_artifact(best_model_path, artifact_path="model")
        print(f"Logged model artifact from: {best_model_path}")
    else:
        print(f"Could not find model at {best_model_path}")

    print("MLflow run completed.")