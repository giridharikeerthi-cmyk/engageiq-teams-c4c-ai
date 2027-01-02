import os
from dotenv import load_dotenv
load_dotenv()
import json
import requests
from flask import Flask, request, jsonify
from msal import ConfidentialClientApplication
from ollama import chat

app = Flask(__name__)

@app.route("/test", methods=["GET"])
def test():
    return jsonify({
        "status": "SUCCESS",
        "message": "Flask API is running"
    })

# ==========================
# CONFIG
# ==========================

TENANT_ID = "TENANT_ID"
CLIENT_ID = "CLIENT_ID"
CLIENT_SECRET = "CLIENT_SECRET"

# ==========================
# GRAPH AUTH
# ==========================

def get_access_token():

    app_auth = ConfidentialClientApplication(
        CLIENT_ID,
        authority=f"https://login.microsoftonline.com/{TENANT_ID}",
        client_credential=CLIENT_SECRET
    )

    token = app_auth.acquire_token_for_client(
        scopes=["https://graph.microsoft.com/.default"]
    )

    return token["access_token"]


# ==========================
# GET TRANSCRIPT
# ==========================

def get_transcript(
    user_id,
    meeting_id,
    access_token
):

    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    transcript_url = (
        f"https://graph.microsoft.com/v1.0/users/{user_id}"
        f"/onlineMeetings/{meeting_id}/transcripts"
    )

    transcript_response = requests.get(
        transcript_url,
        headers=headers
    )

    transcript_response.raise_for_status()

    transcript_json = transcript_response.json()

    content_url = (
        transcript_json["value"][0]
        ["transcriptContentUrl"]
    )

    headers["Accept"] = "text/vtt"

    transcript_content = requests.get(
        content_url,
        headers=headers
    )

    transcript_content.raise_for_status()

    return transcript_content.text


# ==========================
# CLEAN VTT
# ==========================

def clean_vtt(vtt):

    cleaned = []

    for line in vtt.splitlines():

        line = line.strip()

        if not line:
            continue

        if line.startswith("WEBVTT"):
            continue

        if "-->" in line:
            continue

        cleaned.append(line)

    return "\n".join(cleaned)


# ==========================
# OLLAMA
# ==========================

def summarize_transcript(transcript_text):

    prompt = f"""
Analyze the meeting transcript.

Return ONLY valid JSON.

{{
    "meeting_summary":"",
    "customer_requirements":[],
    "action_items":[],
    "risks":[],
    "next_steps":[]
}}

Transcript:

{transcript_text}
"""

    response = chat(
        model="qwen2.5:7b",
        format="json",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return json.loads(
        response["message"]["content"]
    )


# ==========================
# API
# ==========================

@app.route("/summarizeMeeting", methods=["POST"])
def summarize_meeting():

    data = request.json

    user_id = data["user_id"]
    meeting_id = data["meeting_id"]

    token = get_access_token()

    transcript = get_transcript(
        user_id,
        meeting_id,
        token
    )

    cleaned_transcript = clean_vtt(
        transcript
    )

    summary = summarize_transcript(
        cleaned_transcript
    )

    return jsonify(
        {
            "status": "SUCCESS",
            "summary": summary
        }
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=false,
        use_reloader=False
    )