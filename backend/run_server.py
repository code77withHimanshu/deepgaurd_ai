#!/usr/bin/env python3
"""
Convenience script to run the DeepGuard API server
"""

import uvicorn
import sys
import os

def main():
    """Run the FastAPI server"""
    print("=" * 60)
    print("  Starting DeepGuard API Server")
    print("=" * 60)
    print()
    print("  API will be available at:")
    print("  - http://localhost:8000")
    print("  - http://127.0.0.1:8000")
    print()
    print("  API Documentation:")
    print("  - Swagger UI: http://localhost:8000/docs")
    print("  - ReDoc: http://localhost:8000/redoc")
    print()
    print("  Press Ctrl+C to stop the server")
    print("=" * 60)
    print()

    try:
        uvicorn.run(
            "app.main:app",
            host="0.0.0.0",
            port=8000,
            reload=True,
            log_level="info"
        )
    except KeyboardInterrupt:
        print("\n" + "=" * 60)
        print("  Server stopped")
        print("=" * 60)
        sys.exit(0)

if __name__ == "__main__":
    main()
