from fastapi import FastAPI

from support_agent import __version__
from support_agent.config import settings

app = FastAPI(title="Support Agent", version=__version__)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "env": settings.app_env}