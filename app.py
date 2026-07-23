import logging

from fastapi import FastAPI
from fastapi.responses import RedirectResponse

logger = logging.getLogger(__name__)

app = FastAPI(title="Sample Project")

@app.get("/")
def root():
    return RedirectResponse("/docs")

@app.get("/health")
def health():
    logger.info('Health check requested')
    return {"status": "healthy"}