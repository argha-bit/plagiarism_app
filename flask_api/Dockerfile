FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy code
COPY . .

# Train the ML model during image build
RUN python model.py

EXPOSE 5000

CMD ["python", "app.py"]
