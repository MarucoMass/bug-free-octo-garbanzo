from producto import producto_service


def obtener_productos():
    try:
        return producto_service.obtener_productos()
    except Exception as e:
        print(f"ERROR en controller de obtener productos: {e}")