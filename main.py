from fastapi import FastAPI, UploadFile, File
from fastapi.responses import HTMLResponse
import boto3
import json

app = FastAPI(title="Resonance CBT")

# Serve the Frontend Interface
@app.get("/", response_class=HTMLResponse)
async def serve_ui():
    with open("index.html", "r") as file:
        return file.read()

# Handle Audio Uploads
@app.post("/api/sonic/audio")
async def process_audio(audio_file: UploadFile = File(...)):
    try:
        # Move the client initialization inside the function!
        # This stops the server from crashing on startup while you wait for keys.
        bedrock_client = boto3.client(service_name='bedrock-runtime', region_name='us-east-1')
        
        audio_bytes = await audio_file.read()
        
        request_body = {
            "messages": [
                {
                    "role": "user",
                    "content": [{"audio": {"format": "wav", "source": {"bytes": audio_bytes}}}]
                }
            ]
        }
        
        # Invoke Nova Sonic
        response = bedrock_client.invoke_model(
            modelId='amazon.nova-sonic-v1', 
            contentType='application/json',
            accept='application/json',
            body=json.dumps(request_body)
        )
        
        return {"status": "success", "message": "Audio sent to AWS!"}

    except Exception as e:
        print(f"AWS Setup Pending: {e}")
        return {"status": "error", "message": "Waiting for AWS connection..."}


        





















        