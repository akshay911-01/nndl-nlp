from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from assistant import handle_user_input

app = FastAPI()

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat")
async def chat(user_input: str = Form(...)):  # Form(...) makes it required
    response = handle_user_input(user_input)   # pass it correctly
    return {"reply": response}
