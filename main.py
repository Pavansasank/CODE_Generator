from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from dotenv import load_dotenv
from groq import Groq
import os
import time

load_dotenv()

app = FastAPI()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

templates = Jinja2Templates(
    directory="templates"
)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


@app.get("/")
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


class PromptRequest(BaseModel):
    prompt: str

class CodeRequest(BaseModel):
    code: str

@app.post("/generate")

def generate_code(data: PromptRequest):

    start = time.time()

    print("Calling Groq...")
    
    response = client.chat.completions.create(

        model="llama-3.1-8b-instant",
        
        messages=[
            {
                "role": "system",
                "content":
                """
                You are an expert software engineer.

                Generate only code.

                Do not explain.

                Do not add markdown.

                Do not add comments unless necessary.
                """
            },
            {
                "role": "user",
                "content": data.prompt
            }
        ]
    )
    print(
        f"Groq finished in {time.time()-start:.2f}s"
    )

    
@app.post("/explain")
def explain_code(data: CodeRequest):

    response = client.chat.completions.create(

        model="llama-3.1-8b-instant",

        messages=[
            {
                "role": "system",
                "content":
                """
                You are an expert programming tutor.

                Explain the code clearly.

                Break the explanation into steps.

                Be beginner friendly.
                """
            },
            {
                "role": "user",
                "content":
                f"""
                Explain this code:

                {data.code}
                """
            }
        ]
    )

    explanation = (
        response
        .choices[0]
        .message
        .content
    )

    return {
        "explanation":
        explanation
    }

    code = response.choices[0].message.content

    return {
        "code": code
    }