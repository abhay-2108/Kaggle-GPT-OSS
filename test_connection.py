#!/usr/bin/env python3
"""
Simple test script to debug Ollama connection
"""

import requests
import json

def test_ollama_connection():
    """Test basic Ollama connection"""
    
    # Test 1: Simple GET request to check if Ollama is running
    print("Testing basic Ollama connection...")
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        print(f"GET /api/tags: {response.status_code}")
        if response.status_code == 200:
            print("✅ Ollama is running and responding")
            models = response.json()
            print(f"Available models: {[m['name'] for m in models.get('models', [])]}")
        else:
            print(f"❌ Unexpected status code: {response.status_code}")
    except Exception as e:
        print(f"❌ GET request failed: {e}")
    
    # Test 2: Simple POST request with minimal data
    print("\nTesting simple POST request...")
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "mistral:7b",
                "prompt": "Hi",
                "stream": False
            },
            timeout=60
        )
        print(f"POST /api/generate: {response.status_code}")
        if response.status_code == 200:
            print("✅ POST request successful")
            result = response.json()
            print(f"Response: {result.get('response', 'No response')[:100]}...")
        else:
            print(f"❌ POST failed: {response.text}")
    except Exception as e:
        print(f"❌ POST request failed: {e}")
    
    # Test 3: Test with gpt-oss:20b
    print("\nTesting with gpt-oss:20b...")
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "gpt-oss:20b",
                "prompt": "Hi",
                "stream": False
            },
            timeout=120  # Longer timeout for larger model
        )
        print(f"POST /api/generate (gpt-oss): {response.status_code}")
        if response.status_code == 200:
            print("✅ gpt-oss:20b request successful")
            result = response.json()
            print(f"Response: {result.get('response', 'No response')[:100]}...")
        else:
            print(f"❌ gpt-oss POST failed: {response.text}")
    except Exception as e:
        print(f"❌ gpt-oss POST request failed: {e}")

if __name__ == "__main__":
    test_ollama_connection() 