from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Armazenamento em memória
_tarefas = {}
_proximo_id = 1

class TarefaIn(BaseModel):
    titulo: str

class TarefaUpdate(BaseModel):
    titulo: str
    concluida: bool

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/tarefas", status_code=201)
def criar(tarefa: TarefaIn):
    global _proximo_id
    nova = {
        "id": _proximo_id,
        "titulo": tarefa.titulo,
        "concluida": False
    }
    _tarefas[_proximo_id] = nova
    _proximo_id += 1
    return nova

# --- NOVAS ROTAS ABAIXO ---

# GET /tarefas -> Lista todas as tarefas
@app.get("/tarefas")
def listar_todas():
    return list(_tarefas.values())

# GET /tarefas/{id} -> Busca uma tarefa específica
@app.get("/tarefas/{id}")
def buscar_uma(id: int):
    if id not in _tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return _tarefas[id]

# PUT /tarefas/{id} -> Atualiza título e status
@app.put("/tarefas/{id}")
def atualizar(id: int, tarefa: TarefaUpdate):
    if id not in _tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    
    _tarefas[id]["titulo"] = tarefa.titulo
    _tarefas[id]["concluida"] = tarefa.concluida
    return _tarefas[id]