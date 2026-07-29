from fastapi import APIRouter

from producto import producto_controller


router = APIRouter()

@router.get("/productos")
def obtener_productos():
    return producto_controller.obtener_productos()