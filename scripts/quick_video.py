#!/usr/bin/env python3
"""
Quick AI Video Generator - 1 second videos from text!
Use cloud APIs (Replicate) for instant results without GPU needed.
"""

import os
import requests
import json
from dotenv import load_dotenv


# Load environment variables
load_dotenv()

REPLICATE_TOKEN = os.getenv("REPLICATE_TOKEN")
API_URL = "https://api.replicate.com/v1/predictions"


def generate_ai_video(prompt, output_file="ai_video.mp4"):
    """
    Generate a 1-second AI video from text prompt

    Args:
        prompt: Text description of the video you want
        output_file: Name and path of output video file

    Returns:
        True if generation succeeded, False otherwise
    """

    # Create .env file if it doesn't exist
    if not os.path.exists(".env"):
        with open(".env", "w") as f:
            f.write(f"REPLICATE_TOKEN={REPLICATE_TOKEN}\n")

    # API request payload
    response = requests.post(
        API_URL,
        headers={"Authorization": f"Token {REPLICATE_TOKEN}"},
        json={
            "input": {
                "prompt": prompt,
                "video_length": 0.5,  # ~1 second output
                "fps": 8
            },
            "version": "67a19304c4b6f0c608c9b92e7d8b72dc8cfc83b6e94954c0e5c5f0a9a9"
        }
    )

    if response.status_code != 201:
        print(f"❌ Failed to start generation: {response.status_code}")
        return False

    # Poll for completion
    prediction_id = response.json()["id"]
    print(f"✨ Generation started (ID: {prediction_id})...")

    max_attempts = 300  # ~15 minutes wait
    attempts = 0

    while attempts < max_attempts:
        status_data = requests.get(
            f"{API_URL}/{prediction_id}",
            headers={"Authorization": f"Token {REPLICATE_TOKEN}"}
        )

        if status_data.status_code != 200:
            break

        data = status_data.json()
        status = data["status"]

        # Check for errors
        if "stderr" in data and data.get("status") == "error":
            print(f"❌ Generation failed: {data.get('stderr', 'Unknown error')}")
            return False

        if status == "succeeded":
            video_url = data["output"][0]
            print("✅ Video generated!")

            # Download the video
            try:
                video_bytes = requests.get(video_url).content
                with open(output_file, "wb") as f:
                    f.write(video_bytes)
                print(f"🎬 Saved to: {output_file}")
                return True
            except Exception as e:
                print(f"⚠️  Download failed: {e}")
                return False

        attempts += 1
        time.sleep(5)


# Example usage
if __name__ == "__main__":
    import time

    prompts = [
        "Cyberpunk city at night with neon lights",
        "Dragon breathing fire over ancient castle",
        "Robot walking on Mars surface",
        "Cherry blossoms falling in slow motion"
    ]

    print("=" * 50)
    print("AI Video Generator 🔥")
    print("=" * 50)

    prompt = input("\nEnter video prompt (or 'quit' to exit): ").strip()

    if prompt.lower() != "quit":
        output = f"video_{int(time.time())}.mp4"
        success = generate_ai_video(prompt, output)
        print(f"\n{'✅ Success!' if success else '❌ Failed'}")
