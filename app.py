from fastapi import FastAPI
from fastapi.responses import RedirectResponse

app = FastAPI(title="Sample Project")

@app.get("/")
def root():
    return RedirectResponse("/docs")
