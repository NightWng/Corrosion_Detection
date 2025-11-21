# Use an official Python runtime as a parent image
# slim version would be ideal to keep image size small but barebones python is missing alot of dependencies
# can go through and find exactly which libraries are needed and install them individually
# however for now we will use the full python image to avoid issues with missing dependencies
FROM python:3.9

# Set the working directory in the container
WORKDIR /app

# The line below uses ap-get (Package manager for Debian-based distributions) to install 
# low level linux system library related to graphics called libGL.so1
# This line will istall it directly within the container
# RUN apt-get update && apt-get install -y libgl1

#    This ensures they are present regardless of the base image version
RUN apt-get update && apt-get install -y libgl1 libglib2.0-0

# Copy the requirements file into the container
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application's code into the container
COPY . .

# Command to run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]