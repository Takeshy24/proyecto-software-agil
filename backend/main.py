from fastapi import FastAPI

app = FastAPI(title="Proyecto Software Ágil", version="0.1.0")


@app.get("/")
def read_root():
    return {"message": "API del proyecto-software-agil"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
