#!/usr/bin/env python3
"""
Simple server starter script
"""

import uvicorn
from api.rest import app

if __name__ == "__main__":
    print("Starting Agentic AI Agent Builder API server...")
    print("Server will be available at: http://127.0.0.1:8000")
    print("API Documentation: http://127.0.0.1:8000/docs")
    print("\nPress Ctrl+C to stop the server")
    
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)