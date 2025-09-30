# # agent/Dockerfile
# FROM python:3.12-slim

# # Install system deps
# RUN apt-get update && apt-get install -y \
#   wget ca-certificates gnupg2 ffmpeg pulseaudio \
#   libnss3 libxss1 libasound2 libatk1.0-0 libatk-bridge2.0-0 libx11-xcb1 \
#   libgtk-3-0 libx11-dev libdrm2 libgbm1 xvfb chromium \
#   && rm -rf /var/lib/apt/lists/*

# # Install Node (for puppeteer)
# RUN curl -fsSL https://deb.nodesource.com/setup_20.x | bash - && apt-get install -y nodejs

# WORKDIR /app

# # Copy requirements for python part
# COPY agent/requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# # Install puppeteer in app folder so puppeteer downloads Chromium if needed
# COPY agent/package.json agent/package-lock.json* ./agent/
# RUN cd agent && npm ci --unsafe-perm

# # Copy code
# COPY agent/ ./agent/
# COPY agent_app/ ./agent_app/   # python control api (see below)

# EXPOSE 9000

# # Use tini or direct CMD; run python FastAPI control server
# CMD ["uvicorn", "agent_app.app:app", "--host", "0.0.0.0", "--port", "9000"]



# Dockerfile (for building from inside the /agent directory)
FROM python:3.12-slim

ENV DEBIAN_FRONTEND=noninteractive
WORKDIR /app

# System deps (Chromium + libs)
RUN apt-get update \
  && apt-get install -y --no-install-recommends \
      ca-certificates curl gnupg dirmngr wget \
      ffmpeg pulseaudio \
      build-essential \
      libnss3 libxss1 libasound2 libatk1.0-0 libatk-bridge2.0-0 libx11-xcb1 \
      libgtk-3-0 libdrm2 libgbm1 xvfb fonts-liberation \
      chromium \
  && rm -rf /var/lib/apt/lists/*

# Node.js for Puppeteer
RUN curl -fsSL https://deb.nodesource.com/setup_20.x | bash - \
  && apt-get update \
  && apt-get install -y --no-install-recommends nodejs \
  && rm -rf /var/lib/apt/lists/*

# Let puppeteer find the system chromium
ENV PUPPETEER_EXECUTABLE_PATH=/usr/bin/chromium

# Python deps (now local path)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Node deps (now local path)
COPY package.json package-lock.json* ./
RUN if [ -f package-lock.json ]; then npm ci --no-audit --no-fund --unsafe-perm; \
    else npm install --no-audit --no-fund --unsafe-perm; fi \
 && npm cache clean --force

# App code (copy everything in this folder)
COPY . .

EXPOSE 9000

# Start FastAPI app defined in app.py (app = FastAPI(...))
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "9000"]
