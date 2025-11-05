from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Administrador(BaseModel):
    id: int
    nombre: str
    email: str

class Categoria(BaseModel):
    id: int
    nombre: str
    descripcion: str

class Comprador(BaseModel):
    id: int
    nombre: str
    email: str

class Producto(BaseModel):
    id: int
    nombre: str
    precio: float
    categoria_id: int

class Usuario(BaseModel):
    id: int
    nombre: str
    rol: str

class Vendedor(BaseModel):
    id: int
    nombre: str
    tienda: str




@app.get("/")
def read_root():
    return {"message": "API simple de ejemplo"}


@app.post("/administrador/")
def crear_administrador(admin: Administrador):
    return {"mensaje": "Administrador creado", "data": admin}

@app.get("/administrador/{admin_id}")
def obtener_administrador(admin_id: int):
    return {"mensaje": f"Datos del administrador {admin_id}"}


@app.post("/categoria/")
def crear_categoria(cat: Categoria):
    return {"mensaje": "Categoría creada", "data": cat}

@app.get("/categoria/{cat_id}")
def obtener_categoria(cat_id: int):
    return {"mensaje": f"Datos de la categoría {cat_id}"}

@app.post("/comprador/")
def crear_comprador(comp: Comprador):
    return {"mensaje": "Comprador creado", "data": comp}

@app.get("/comprador/{comp_id}")
def obtener_comprador(comp_id: int):
    return {"mensaje": f"Datos del comprador {comp_id}"}


@app.post("/producto/")
def crear_producto(prod: Producto):
    return {"mensaje": "Producto creado", "data": prod}

@app.get("/producto/{prod_id}")
def obtener_producto(prod_id: int):
    return {"mensaje": f"Datos del producto {prod_id}"}


@app.post("/usuario/")
def crear_usuario(user: Usuario):
    return {"mensaje": "Usuario creado", "data": user}

@app.get("/usuario/{user_id}")
def obtener_usuario(user_id: int):
    return {"mensaje": f"Datos del usuario {user_id}"}


@app.post("/vendedor/")
def crear_vendedor(vend: Vendedor):
    return {"mensaje": "Vendedor creado", "data": vend}

@app.get("/vendedor/{vend_id}")
def obtener_vendedor(vend_id: int):
    return {"mensaje": f"Datos del vendedor {vend_id}"}
