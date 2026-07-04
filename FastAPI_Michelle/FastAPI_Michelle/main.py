from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

from fastapi import FastAPI

from modelos.clientes import Cliente
from modelos.facturas import Factura
from modelos.transacciones import Transaccion

app = FastAPI()


lista_clientes = []
lista_facturas = []
lista_transacciones = []



@app.get("/clientes")
def listar_clientes():
    return {"clientes": lista_clientes}


@app.get("/clientes/{id}")
def obtener_cliente(id: int):
    for cliente in lista_clientes:
        if cliente.id == id:
            return {"cliente": cliente}
    return {"mensaje": "Cliente no encontrado"}


@app.post("/clientes")
def crear_cliente(cliente: Cliente):
    lista_clientes.append(cliente)
    return {"mensaje": "Cliente creado", "cliente": cliente}


@app.put("/clientes/{id}")
def actualizar_cliente(id: int, datos: Cliente):
    for i, cliente in enumerate(lista_clientes):
        if cliente.id == id:
            lista_clientes[i] = datos
            return {"mensaje": "Cliente actualizado", "cliente": datos}
    return {"mensaje": "Cliente no encontrado"}


@app.delete("/clientes/{id}")
def eliminar_cliente(id: int):
    for i, cliente in enumerate(lista_clientes):
        if cliente.id == id:
            lista_clientes.pop(i)
            return {"mensaje": "Cliente eliminado"}
    return {"mensaje": "Cliente no encontrado"}



@app.get("/facturas")
def listar_facturas():
    return {"facturas": lista_facturas}


@app.get("/facturas/{id}")
def obtener_factura(id: int):
    for factura in lista_facturas:
        if factura.id == id:
            return {"factura": factura}
    return {"mensaje": "Factura no encontrada"}


@app.post("/facturas")
def crear_factura(factura: Factura):
    lista_facturas.append(factura)
    return {"mensaje": "Factura creada", "factura": factura}


@app.put("/facturas/{id}")
def actualizar_factura(id: int, datos: Factura):
    for i, factura in enumerate(lista_facturas):
        if factura.id == id:
            lista_facturas[i] = datos
            return {"mensaje": "Factura actualizada", "factura": datos}
    return {"mensaje": "Factura no encontrada"}


@app.delete("/facturas/{id}")
def eliminar_factura(id: int):
    for i, factura in enumerate(lista_facturas):
        if factura.id == id:
            lista_facturas.pop(i)
            return {"mensaje": "Factura eliminada"}
    return {"mensaje": "Factura no encontrada"}




@app.get("/transacciones")
def listar_transacciones():
    return {"transacciones": lista_transacciones}


@app.get("/transacciones/{id}")
def obtener_transaccion(id: int):
    for transaccion in lista_transacciones:
        if transaccion.id == id:
            return {"transaccion": transaccion}
    return {"mensaje": "Transacción no encontrada"}


@app.post("/transacciones")
def crear_transaccion(transaccion: Transaccion):
    lista_transacciones.append(transaccion)
    return {"mensaje": "Transacción creada", "transaccion": transaccion}


@app.put("/transacciones/{id}")
def actualizar_transaccion(id: int, datos: Transaccion):
    for i, transaccion in enumerate(lista_transacciones):
        if transaccion.id == id:
            lista_transacciones[i] = datos
            return {"mensaje": "Transacción actualizada", "transaccion": datos}
    return {"mensaje": "Transacción no encontrada"}


@app.delete("/transacciones/{id}")
def eliminar_transaccion(id: int):
    for i, transaccion in enumerate(lista_transacciones):
        if transaccion.id == id:
            lista_transacciones.pop(i)
            return {"mensaje": "Transacción eliminada"}
    return {"mensaje": "Transacción no encontrada"}