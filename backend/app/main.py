from fastapi import FastAPI

app = FastAPI(title="SIH26006 Freight Intelligence")

@app.get("/health")
def health():
      return {"status":"ok"}


