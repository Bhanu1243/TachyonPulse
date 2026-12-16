import asyncio
import time
from fastapi import APIRouter

router = APIRouter()

@router.get("/io")
async def io_wait():
    await asyncio.sleep(1)
    return {"ok": True}

@router.get("/blocking")
async def blocking():
    time.sleep(1)  # event loop ni block chestundi
    return {"ok": True}

@router.get("/cpu")
async def cpu():
    result = sum(i * i for i in range(10_000_000))
    return {"sum": result}