"""
Demo-only FastAPI service for testing a frontend video player.

This service does not contact Vidsrc or decrypt/extract third-party streams.
It returns a publicly available HLS test stream so the frontend can be tested.
"""

from typing import Literal

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Tuff Demo Video API",
    description="Demo API for testing authorized HLS playback and frontend integration.",
    version="1.0.0",
)

# Open CORS is convenient for a temporary frontend test deployment.
# Restrict allow_origins to your production website before using this publicly.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

DEMO_HLS_URL = "https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8"


@app.get("/")
async def root():
    return {
        "name": "Tuff Demo Video API",
        "status": "online",
        "docs": "/docs",
        "health": "/health",
        "test_stream": "/test-stream",
    }


@app.get("/health")
async def health():
    return {"ok": True, "service": "tuff-demo-api"}


@app.get("/test-stream")
async def test_stream():
    return {
        "title": "HLS Test Stream",
        "sources": [{"url": DEMO_HLS_URL, "type": "hls"}],
        "tracks": [],
        "encrypted": False,
        "demo": True,
    }


@app.get("/extract")
async def demo_extract(
    media_type: Literal["movie", "tv", "anime"] = Query("movie", alias="type"),
    id: str = Query("demo"),
    season: int | None = Query(None, ge=1),
    episode: int | None = Query(None, ge=1),
    lang: Literal["sub", "dub"] = Query("sub"),
):
    """
    Demo-compatible response shape for frontend testing only.
    The supplied id/season/episode are echoed; no third-party site is accessed.
    """
    return {
        "title": "Demo HLS stream",
        "request": {
            "id": id,
            "type": media_type,
            "season": season,
            "episode": episode,
            "lang": lang if media_type == "anime" else None,
        },
        "sources": [{"url": DEMO_HLS_URL, "type": "hls"}],
        "tracks": [],
        "encrypted": False,
        "demo": True,
        "message": "This is a public test stream, not a real movie or TV source.",
    }
