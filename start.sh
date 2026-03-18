#!/bin/bash
set -e
echo "Starting AI-Powered Personal Finance Tracker..."
uvicorn app:app --host 0.0.0.0 --port 9084 --workers 1
