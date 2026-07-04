# FastAPI_Michelle

## Descripción

FastAPI_Michelle es una API REST desarrollada en Python con FastAPI que permite gestionar la información de clientes, facturas y transacciones. El proyecto fue realizado con fines académicos para demostrar el funcionamiento de una API utilizando operaciones CRUD.

## Tecnologías utilizadas

- Python 3.13
- FastAPI
- Uvicorn
- Pydantic

## Estructura del proyecto

```
FastAPI_Michelle/
│
├── modelos/
│   ├── clientes.py
│   ├── facturas.py
│   └── transacciones.py
│
├── main.py
├── README.md
├── requirements.txt
├── base_datos.sql
└── .gitignore
```

## Funcionalidades

### Clientes
- Crear cliente
- Consultar clientes
- Actualizar cliente
- Eliminar cliente

### Facturas
- Crear factura
- Consultar facturas
- Actualizar factura
- Eliminar factura

### Transacciones
- Crear transacción
- Consultar transacciones
- Actualizar transacción
- Eliminar transacción

## Instalación

1. Crear un entorno virtual

```bash
python -m venv .mi_env
```

2. Activar el entorno virtual

Windows

```bash
.mi_env\Scripts\activate
```

3. Instalar dependencias

```bash
pip install -r requirements.txt
```

4. Ejecutar el servidor

```bash
uvicorn main:app --reload
```

## Documentación

Abrir en el navegador:

```
http://127.0.0.1:8000/docs
```

## Autor

Michelle