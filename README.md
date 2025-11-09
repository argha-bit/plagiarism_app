# Plagiarism Checker (Flask + Streamlit + Docker)

This project is a simple plagiarism checker web application built using Flask (API), Streamlit (UI), and Docker for containerization. It allows users to upload two text files and checks for plagiarism using a machine learning model based on cosine similarity.

## Features
- **Flask API**: Accepts two text files, computes similarity, and predicts plagiarism using a logistic regression model.
- **Streamlit App**: User-friendly web interface to upload files and view results, including highlighted matching text.
- **Dockerized**: Easily run both services using Docker Compose.

## Project Structure
```
docker-compose.yml
flask_api/
  app.py
  Dockerfile
  model.py
  requirements.txt
  utils.py
streamlit_app/
  app.py
  Dockerfile
  requirements.txt
```

## Getting Started
### Prerequisites
- Docker
- Docker Compose

### Build and Run
1. Clone the repository and navigate to the project folder.
2. Build and start the services:
   ```powershell
   docker-compose up --build
   ```
3. Access the Streamlit app at [http://localhost:8501](http://localhost:8501).

## API Usage
- **Endpoint**: `/check` (POST)
- **Payload**: Two files (`original`, `submission`)
- **Response**: JSON with similarity score, plagiarism prediction, probability, and highlighted text.

## How It Works
- The Flask API trains a simple logistic regression model on synthetic data during build.
- Cosine similarity is calculated using TF-IDF vectors.
- The Streamlit app interacts with the API and displays results.

## File Descriptions
- `flask_api/app.py`: Main Flask API logic.
- `flask_api/model.py`: Model training and saving.
- `flask_api/utils.py`: Utility functions for similarity and highlighting.
- `streamlit_app/app.py`: Streamlit UI logic.
- `docker-compose.yml`: Multi-container orchestration.

## License
MIT

## Author
Argha Roy
