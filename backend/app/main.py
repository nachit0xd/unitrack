from fastapi import FastAPI

app = FastAPI(title="UniTrack API")


@app.get("/health", include_in_schema=False)
async def health() -> dict[str, str]:
    return {"status": "ok"}
