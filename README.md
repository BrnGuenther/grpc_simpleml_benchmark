# gRPC Machine Learning Prediction Service

A simple gRPC-based machine learning prediction service using Python. This project demonstrates how to build and deploy a machine learning model as a gRPC service with a client-server architecture.

## Disclaimer

Most of this code was written by Avi Chawla as part of the MLOps/LLMOps Course available on dailydoseofdatascience.com.

Here we just have a practical demonstration and study about gRPC topic.

## Project Overview

This project contains:

- A simple linear regression model for predictions
- gRPC server that serves the ML model
- gRPC client for making prediction requests
- Protocol buffer definitions for communication
- Docker support for containerization

## Step-by-Step Setup and Usage

### 1. Install Dependencies

```
uv sync
```

and activate the environment:

```
source .venv/bin/activate
# On Windows use:
.venv\Scripts\activate
```

### 2. Train the Machine Learning Model

```
python train.py
```

This will:

- Train a simple linear regression model (y = 2x)
- Save the model to `model.pkl`
- Display model coefficients

### 3. Generate gRPC Code from Protocol Buffer

```
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. prediction.proto
```

This command generates:

- `prediction_pb2.py` - Protocol buffer message classes
- `prediction_pb2_grpc.py` - gRPC service classes

### 4. Build Docker Image

Make sure you have Docker installed and running. Then build the Docker image:

```
docker build -t grpc-server .
```

### 5. Run Docker Container

```
docker run -p 5000:5000 grpc-server
```

### 6. Check with gRPC client

In a separate terminal, run the client:

```
python client.py
```

This will send a prediction request to the gRPC server and display the response.

### 7. Benchmark vs REST Flask API

A Flask REST API was created to compare its latency with gRPC.

Run it in other terminal with:

```
python rest_server.py
```

then, you can run both

```
python bench_grpc.py

python bench_rest.py
```

Average latency metrics will be displayed on terminal

Here's a quick comparision

For gRPC:
```
Requests: 200
Mean latency: 0.88 ms
Median latency: 0.79 ms
P95 latency: 1.17 ms
Min latency: 0.62 ms
Max latency: 9.85 ms
```

For REST:
```
Requests: 200
Mean latency: 3.26 ms
Median latency: 2.69 ms
P95 latency: 5.04 ms
Min latency: 2.34 ms
Max latency: 56.70 ms
```

In this experiment, gRPC achieved lower latency than REST across all measured metrics.