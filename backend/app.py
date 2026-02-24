from fastapi import FastAPI

app = FastAPI()
@app.get('/chat')
def chat():
    return {'response': 'Streaming LLM response context...'}
