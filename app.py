import os
import json
from collections import defaultdict
from datetime import datetime, timedelta, timezone

import firebase_admin
from firebase_admin import credentials, firestore
from flask import Flask, render_template

if not firebase_admin._apps:
    firebase_json = os.environ.get("FIREBASE_CREDENTIALS")

    if not firebase_json:
        raise RuntimeError("Falta la variable FIREBASE_CREDENTIALS en Render")

    cred = credentials.Certificate(json.loads(firebase_json))
    firebase_admin.initialize_app(cred)

db = firestore.client()
app = Flask(__name__)


def fecha_producto(producto):
    valor = producto.get("actualizado")
    if valor is None:
        return None
    if isinstance(valor, datetime):
        return valor
    if hasattr(valor, "timestamp"):
        return datetime.fromtimestamp(valor.timestamp(), tz=timezone.utc)
    return None


@app.route("/")
def inicio():
    productos = []

    for documento in db.collection("catalogo_publico").stream():
        producto = documento.to_dict()
        producto["id"] = documento.id
        productos.append(producto)

    productos.sort(key=lambda p: p.get("nombre", "").lower())

    ahora = datetime.now(timezone.utc)
    recientes = []

    for producto in productos:
        fecha = fecha_producto(producto)
        if fecha and ahora - fecha <= timedelta(days=7):
            recientes.append(producto)

    destacados = recientes[:8] if recientes else productos[:8]

    por_categoria = defaultdict(list)
    for producto in productos:
        categoria = producto.get("categoria") or "Sin categoría"
        por_categoria[categoria].append(producto)

    categorias = sorted(por_categoria.keys())

    productos_js = [
        {
            "id": p.get("id"),
            "codigo": p.get("codigo", ""),
            "nombre": p.get("nombre", ""),
            "descripcion": p.get("descripcion", ""),
            "categoria": p.get("categoria", ""),
            "marca": p.get("marca", ""),
            "precio": p.get("precio", 0),
            "disponibilidad": p.get("disponibilidad", "agotado"),
        }
        for p in productos
    ]

    return render_template(
        "index.html",
        productos=productos,
        destacados=destacados,
        categorias=categorias,
        por_categoria=dict(por_categoria),
        productos_js=productos_js,
    )


if __name__ == "__main__":
    app.run(debug=True)
