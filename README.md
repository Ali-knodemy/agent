# AI Agent container application


# Python 3.10+ (check with python3 --version)

# Node.js v18+ or v20 (check with node -v)

# ffmpeg and espeak (for /tts)
brew install ffmpeg espeak
# Set up Python environment
# Create and activate a venv
python3 -m venv venv
source venv/bin/activate   # on macOS/Linux
# .\venv\Scripts\activate  # on Windows PowerShell

# Install Python dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Install Node dependencies
npm install


# Run FastAPI app
python -m uvicorn app:app --reload --host 0.0.0.0 --port 9000
