# # agent_app/app.py
# from fastapi import FastAPI
# from pydantic import BaseModel
# import subprocess, shlex, json
# from typing import Optional

# app = FastAPI()

# STATE = {"join_proc": None}

# class JoinReq(BaseModel):
#     meeting_number: str
#     passcode: Optional[str] = ""
#     display_name: Optional[str] = "AI Agent"
#     role: int = 0
#     video_device: Optional[str] = None
#     audio_device: Optional[str] = None

# @app.post("/join")
# async def join(req: JoinReq):
#     control = {
#         "action": "join",
#         "mn": req.meeting_number,
#         "pwd": req.passcode,
#         "name": req.display_name,
#         "role": req.role
#     }
#     open("/app/agent/control.json", "w").write(json.dumps(control))

#     if STATE["join_proc"] and STATE["join_proc"].poll() is None:
#         return {"status": "already running"}

#     cmd = ["node", "/app/agent/agent_launcher.js"]
#     STATE["join_proc"] = subprocess.Popen(cmd)
#     return {"status": "launching"}

# @app.post("/leave")
# async def leave():
#     open("/app/agent/control.json", "w").write(json.dumps({"action": "leave"}))
#     p = STATE.get("join_proc")
#     if p:
#         p.terminate()
#     return {"status": "left"}

# @app.post("/tts")
# async def tts_play(payload: dict):
#     text = payload.get("text")
#     device = payload.get("device", "hw:Loopback,1,0")
#     tmp = "/tmp/tts.wav"
#     subprocess.run(shlex.split(f'espeak -w {tmp} "{text}"'))
#     cmd = f"ffmpeg -re -i {tmp} -f alsa {device}"
#     subprocess.Popen(shlex.split(cmd))
#     return {"ok": True}
 

# new code 

# app.py
from fastapi import FastAPI
from pydantic import BaseModel
import subprocess, shlex, json
from typing import Optional
from pathlib import Path

app = FastAPI()

STATE = {"join_proc": None}
CONTROL_PATH = Path("/app/control.json")     # <-- fixed
LAUNCHER_JS = "/app/agent_launcher.js"       # <-- fixed

class JoinReq(BaseModel):
    meeting_number: str
    passcode: Optional[str] = ""
    display_name: Optional[str] = "AI Agent"
    role: int = 0
    video_device: Optional[str] = None
    audio_device: Optional[str] = None

@app.get("/")
def root():
    return {"status": "ok"}

@app.post("/join")
async def join(req: JoinReq):
    CONTROL_PATH.write_text(json.dumps({
        "action": "join",
        "mn": req.meeting_number,
        "pwd": req.passcode,
        "name": req.display_name,
        "role": req.role
    }))

    # If already running, don't spawn another
    if STATE["join_proc"] and STATE["join_proc"].poll() is None:
        return {"status": "already running"}

    # Make sure the JS file exists
    if not Path(LAUNCHER_JS).exists():
        return {"error": f"launcher not found at {LAUNCHER_JS}"}

    # Start Node launcher
    STATE["join_proc"] = subprocess.Popen(["node", LAUNCHER_JS])
    return {"status": "launching"}

@app.post("/leave")
async def leave():
    CONTROL_PATH.write_text(json.dumps({"action": "leave"}))
    p = STATE.get("join_proc")
    if p:
        p.terminate()
        STATE["join_proc"] = None
    return {"status": "left"}

@app.post("/tts")
async def tts_play(payload: dict):
    text = payload.get("text", "")
    if not text:
        return {"error": "text is required"}

    device = payload.get("device", "hw:Loopback,1,0")
    tmp = "/tmp/tts.wav"

    # espeak creates a wav; ffmpeg plays it to ALSA device
    subprocess.run(shlex.split(f'espeak -w {tmp} "{text}"'), check=True)
    subprocess.Popen(shlex.split(f"ffmpeg -re -i {tmp} -f alsa {device}"))
    return {"ok": True}
