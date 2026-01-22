from fastapi import FastAPI

app = FastAPI()
# progres development
# progres development
# progres development
# progres development
# progres development
# progres development
# 2progres development
# 2progres development
# 2progres development

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
