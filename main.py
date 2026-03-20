from fastapi import FastAPI

app = FastAPI(title="Products API")


@app.get("/")
def root():
    return {"message": "Products API is running"}
