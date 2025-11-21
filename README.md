# Pipeline Anomaly Detection API: A Proof-of-Concept

This project is an end-to-end computer vision application designed to identify corrosion in pipeline inspection imagery. It serves as a foundational proof-of-concept for a much larger vision: automating the correlation between in-line inspection (ILI) data and field-verified defect analysis.

## The Vision: Bridging the Gap Between ILI and Reality

During my tenure as a Pipeline Integrity Engineering Intern, I was deeply involved in the manual, labor-intensive process of correlating ILI-reported anomalies with field inspection findings. This process involves painstakingly analyzing field photographs and NDE vendor reports to validate and characterize defects like metal loss, SCC, dents, and manufacturing flaws. We would use visual cues in the photos, such as girth weld distance (GWD) markings and gauge locations, to pinpoint the anomaly on the pipe tally and link it back to the raw ILI data.

This manual process, while critical, is a significant bottleneck. I believe AI and computer vision can revolutionize this workflow. The ultimate goal is to develop an intelligent system that can:
1.  **Automatically identify various defect types** from field photos (metal loss, SCC, deformations, etc.).
2.  **Read and interpret contextual information** like GWD markings to auto-locate the anomaly.
3.  **Correlate these visual findings** with raw ILI scan data to provide a rapid, accurate, and data-driven validation of pipeline integrity threats.

Since proprietary ILI and field inspection data are not publicly available, I built this corrosion detector using a public dataset as a tangible first step. It demonstrates the core technical capabilities required to build the larger, more ambitious solution. Check out the deep dive here: https://youtu.be/6m8xX5XZqwQ

## Live Demonstrations

#### 1. API in Action: Detecting Corrosion

The core functionality of the API. An image is sent to the endpoint, and the model returns the image with a bounding box drawn around the detected corrosion.

![API Demo GIF](Demo.gif)

#### 2. MLOps in Action: Experiment Tracking with MLflow

A side-by-side view showing the training script running in the console while the parameters, metrics, and resulting model are automatically logged to the MLflow UI in real-time.

![MLflow Demo GIF](MLFlow.png)

## Technology Stack

| Category              | Technology                                                                                                |
| --------------------- | --------------------------------------------------------------------------------------------------------- |
| **Model & Vision**    | <img src="https://raw.githubusercontent.com/ultralytics/assets/main/logo-social.png" width="120"> (YOLOv8) &nbsp;&nbsp; <img src="https://opencv.org/wp-content/uploads/2023/04/opencv-logo-white.png" width="90"> (OpenCV) |
| **API Backend**       | <img src="https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png" width="100">                             |
| **Deployment**        | <img src="https://www.docker.com/wp-content/uploads/2022/03/Moby-logo.png" width="100">                       |
| **Experiment Tracking** | <img src="https://mlflow.org/docs/latest/_static/MLflow-logo-final-black.png" width="120"> (MLFlow)               |

## Setup and Usage

### Using Docker (Recommended)

This is the simplest and most reliable way to run the application, as it packages all dependencies.

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/Anomaly_Detection.git
    cd Anomaly_Detection
    ```
2.  **Environment Setup:**
    This project requires a Roboflow API key to download the dataset. Create a `.env` file from the provided template:
    ```bash
    # On Windows
    copy .env.example .env

    # On macOS/Linux
    cp .env.example .env
    ```
    Now, open the newly created `.env` file and add your Roboflow API key.

3.  **Build the Docker image:**
    ```bash
    docker build -t corrosion-detector .
    ```
4.  **Run the Docker container:**
    ```bash
    docker run -p 8000:80 corrosion-detector
    ```
5.  Navigate to **`http://localhost:8000/docs`** in your browser to interact with the API.

---

## Architectural Deep Dive & Design Rationale

This section details the "why" behind the technology choices, outlining the trade-offs and alternatives considered at each stage of the project.

### 1. The Model: YOLOv8

I chose YOLOv8 for its state-of-the-art balance between speed and accuracy. For a task like defect detection, where near-real-time performance is a goal, inference speed is a critical advantage. Its architecture allows for highly effective **transfer learning**, enabling me to train a robust custom detector on a relatively small, specialized dataset without needing millions of images. While powerful, it can sometimes struggle with very small or heavily overlapping objects compared to two-stage detectors like **Faster R-CNN**, which I considered but deemed too slow for this use case. **EfficientDet** was another strong alternative, but YOLO's ecosystem and ease of use are currently more mature for rapid prototyping.

### 2. The API: FastAPI

FastAPI was selected for its raw performance and exceptional developer experience. As one of the fastest Python web frameworks, its native `asyncio` support is ideal for handling concurrent requests to an ML model. Its key advantage is the automatic generation of interactive OpenAPI (Swagger UI) documentation, which is invaluable for demos and testing. This, combined with built-in data validation, makes it a more robust choice than simpler frameworks like **Flask**. While a full-featured framework like **Django** is powerful, it would be overkill for a single-purpose microservice like this.

### 3. Deployment: Docker

Containerization with Docker is a foundational MLOps practice that solves the "it works on my machine" problem. It bundles the application, Python dependencies, and all required system-level libraries into a single, portable image. This ensures a consistent, reproducible environment, which is the first step toward scalable orchestration with tools like **Kubernetes**. While **Virtual Machines (VMs)** offer even greater isolation, they are far more resource-intensive. Containers virtualize only the application layer, making them the lightweight and efficient choice for microservice deployments.

### 4. Experiment Tracking: MLflow

Machine learning is an inherently experimental process. I integrated MLflow to bring rigor and reproducibility to model training. It acts as a lab notebook, systematically logging each experiment's parameters, performance metrics, and the resulting `best.pt` model file. This provides a clear, auditable history to compare runs and manage the model lifecycle. While commercial tools like **Weights & Biases (W&B)** offer a more polished UI and advanced features, MLflow's open-source nature and extensibility make it a powerful, standard tool for building a mature MLOps pipeline, and it's a massive improvement over error-prone manual tracking in spreadsheets.

## Future Roadmap & Improvements

This project is a strong foundation, but the path to a production-grade solution is long. Here are the next steps:

#### 1. MLOps & Infrastructure
-   **CI/CD Pipeline:** Implement a GitHub Actions workflow to automatically build, test, and push the Docker image to a container registry (like Docker Hub or ECR).
-   **Cloud Deployment:** Deploy the container to a cloud service like AWS ECS/EKS or Google Cloud Run for a scalable, publicly accessible endpoint.
-   **Database-Backed MLflow:** Transition the MLflow backend from the local filesystem to a shared database (like PostgreSQL) to enable collaborative experiment tracking.

#### 2. Model Enhancements
-   **Expand Defect Taxonomy:** Collect data for other critical defect types (SCC, Dents, etc.) and train a multi-class object detection model.
-   **Segmentation Model:** Transition from object detection (bounding boxes) to instance segmentation (pixel-perfect masks) using models like YOLOv8-Seg or Mask R-CNN for more precise defect sizing.
-   **OCR for GWD Markings:** Train a separate OCR (Optical Character Recognition) model to read text from inspection images to automate the location-finding process.

#### 3. Application & Backend
-   **Dedicated Frontend:** Build a simple React.js frontend to provide a more intuitive user interface for uploading images and viewing results.
-   **Authentication & Security:** Implement API key authentication to secure the endpoint.
-   **Asynchronous Model Inference:** For very large models, move the inference task to a background worker (e.g., Celery) to prevent API timeouts.

## Acknowledgments & Dataset Credits

This project would not have been possible without the public dataset provided by the "Corrodetect" team on Roboflow Universe. Their work in collecting and labeling these images was foundational to the training of the corrosion detection model.

-   **Dataset:** [Corrodetect on Roboflow Universe](https://universe.roboflow.com/corrodetect/corrodetect)
