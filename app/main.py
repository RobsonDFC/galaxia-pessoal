from fastapi import FastAPI

app = FastAPI(
    title="Galáxia Pessoal",
    description="API para montar sua galáxia de animes, músicas e astros favoritos.",
    version="0.1.0",
)

@app.get("/")
def raiz():
    return {"mensagem": "Bem-vindo á Gálaxia Pessoal"}