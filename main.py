from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="IDRI3 API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "status": "✅ IDRI3 API فعال است!",
        "version": "1.0.0",
        "game": "IDRI3 - Tap2Earn",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/health")
async def health():
    return {
        "status": "OK",
        "timestamp": datetime.now(),
        "uptime": "24/7"
    }

@app.post("/api/user/register")
async def register_user(user_id: int, username: str):
    return {
        "success": True,
        "message": "خوش‌آمدید!",
        "user_id": user_id,
        "coins": 0,
        "level": 1
    }

@app.get("/api/user/{user_id}")
async def get_user(user_id: int):
    return {
        "id": user_id,
        "coins": 0,
        "level": 1,
        "tap_power": 1,
        "total_earned": 0,
    }

@app.post("/api/tap")
async def tap_game(user_id: int, coins: int):
    return {
        "success": True,
        "coins": coins,
        "message": "✅ تاپ ثبت شد!"
    }

@app.get("/api/quests/{user_id}")
async def get_daily_quests(user_id: int):
    return {
        "quests": [
            {"id": 1, "title": "YouTube Subscribe @3dri33", "reward": 500},
            {"id": 2, "title": "Telegram Follow @ldri3", "reward": 250},
            {"id": 3, "title": "50 Taps", "reward": 100},
            {"id": 4, "title": "Watch Ad", "reward": 50},
        ]
    }

@app.get("/api/referral/link/{user_id}")
async def get_referral_link(user_id: int):
    return {
        "referral_link": f"https://t.me/idri3_game_bot?start={user_id}",
        "share_text": "IDRI3 Game - درآمد کن!"
    }

@app.get("/api/referral/stats/{user_id}")
async def get_referral_stats(user_id: int):
    return {
        "total_referrals": 0,
        "total_commission": 0,
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
