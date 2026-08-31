#print("Ola Mundo!!!")

from pydantic import BaseModel
from fastapi import FastAPI

app = FastAPI(title="API de Clientes", description="API para gerenciar clientes", version="1.0.0")

class Cliente(BaseModel):
    id: int
    nome: str
    email: str
    telefone: str

clientes = []

@app.get("/")
def index():
    return {"message": "Bem-vindo à API de Clientes!"}

@app.get("/clientes")
def listar_clientes():
    return clientes


@app.post("/clientes")
def criar_cliente(cliente: Cliente):
      cliente.id = len(clientes) + 1
      clientes.append(cliente)
      return cliente

@app.get("/clientes/{cliente_id}")
def obter_cliente(cliente_id: int):
      for cliente in clientes:
          if cliente.id == cliente_id:
              return cliente
      return {"message": "Cliente não encontrado."}

@app.put("/clientes/{cliente_id}")
def atualizar_cliente(cliente_id: int, cliente_atualizado: Cliente):
      for index, cliente in enumerate(clientes):
            if cliente.id == cliente_id:
                  cliente.nome = cliente_atualizado.nome
                  cliente.email = cliente_atualizado.email
                  cliente.telefone = cliente_atualizado.telefone
                  return cliente
      return {"message": "Cliente não encontrado."}

@app.delete("/clientes/{cliente_id}")
def deletar_cliente(cliente_id: int):
      for index, cliente in enumerate(clientes):
            if cliente.id == cliente_id:
                  clientes.pop(index)
            return {"message": "Cliente deletado com sucesso."} 
      
      return {"message": "Cliente não encontrado."}           




