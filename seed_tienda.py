import random
import firebase_admin
from firebase_admin import credentials, firestore

PROJECT_ID = "techstock-e73ef"

if not firebase_admin._apps:
    firebase_admin.initialize_app(options={"projectId": PROJECT_ID})

db = firestore.client()

colores = ["Negro", "Blanco", "Azul", "Rosa", "Verde"]

categorias = [
    {
        "id": "cables",
        "nombre": "Cables",
        "descripcion": "Cables de carga, datos, audio y video",
        "prefijo": "CAB",
        "marcas": ["Ugreen", "Baseus", "Anker", "Generica"],
        "bases": [
            ("Cable USB-C 1 m trenzado", "Carga rápida de 60 W y datos a 480 Mbps", 129),
            ("Cable USB-C a Lightning 1 m", "Certificación MFi y carga de 20 W", 249),
            ("Cable HDMI 2.1 de 2 m", "8K a 60 Hz, HDR y audio envolvente", 199),
            ("Cable USB-A a USB-C de 1.5 m", "Carga de 18 W y transferencia de 5 Gbps", 99),
            ("Cable de audio 3.5 mm de 1 m", "Conectores jack bañados en oro", 79),
        ],
    },
    {
        "id": "cargadores",
        "nombre": "Cargadores",
        "descripcion": "Cargadores de pared, auto y estaciones",
        "prefijo": "CAR",
        "marcas": ["Anker", "Belkin", "Samsung", "Xiaomi", "Generica"],
        "bases": [
            ("Cargador USB-C de 30 W", "Carga rápida PD y protección contra sobrecalentamiento", 349),
            ("Cargador dual USB-A de 24 W", "Dos puertos con carga simultánea", 249),
            ("Cargador inalámbrico de 15 W", "Tecnología Qi2 y base antideslizante", 499),
            ("Cargador para auto de 45 W", "Dos puertos y voltaje inteligente", 399),
            ("Estación de carga de 65 W", "Tres puertos y cable retráctil", 699),
        ],
    },
    {
        "id": "audifonos",
        "nombre": "Audífonos",
        "descripcion": "Audífonos Bluetooth, alámbricos y gaming",
        "prefijo": "AUD",
        "marcas": ["JBL", "Samsung", "Xiaomi", "Generica"],
        "bases": [
            ("Audífonos Bluetooth 5.3", "Cancelación de ruido y 30 horas de batería", 599),
            ("Audífonos alámbricos USB-C", "Micrófono integrado y sonido estéreo", 199),
            ("Audífonos gaming con micrófono", "Sonido envolvente y luces RGB", 449),
            ("Earbuds deportivos", "Resistencia al sudor IPX5 y gancho ajustable", 399),
            ("Audífonos de diadema plegables", "Drivers de 40 mm y almohadillas suaves", 499),
        ],
    },
    {
        "id": "fundas",
        "nombre": "Fundas",
        "descripcion": "Fundas y carcasas para celular",
        "prefijo": "FUN",
        "marcas": ["Generica", "Spigen", "Ugreen"],
        "bases": [
            ("Funda transparente antigolpes", "TPU flexible y bordes reforzados", 149),
            ("Funda compatible con Magsafe", "Imán integrado y acabado mate", 249),
            ("Funda tipo libro", "Tapa con cierre magnético y soporte", 299),
            ("Funda rugged resistente al agua", "Protección IP68 y esquinas reforzadas", 399),
            ("Funda delgada de silicona", "Textura antideslizante y colores pastel", 129),
        ],
    },
    {
        "id": "protectores",
        "nombre": "Protectores",
        "descripcion": "Protectores de pantalla y cámara",
        "prefijo": "PRO",
        "marcas": ["Generica", "Spigen", "Belkin"],
        "bases": [
            ("Protector de pantalla templado", "Dureza 9H y borde 2.5D", 99),
            ("Protector de cámara", "Cristal templado y marco metálico", 79),
            ("Protector de pantalla privacidad", "Filtro antiespía y dureza 9H", 179),
            ("Protector flexible hidrogel", "Auto-reparable y cobertura completa", 129),
            ("Kit protector pantalla y cámara", "Instalación fácil y paño incluido", 149),
        ],
    },
    {
        "id": "bocinas",
        "nombre": "Bocinas",
        "descripcion": "Bocinas Bluetooth y portátiles",
        "prefijo": "BOC",
        "marcas": ["JBL", "Xiaomi", "Generica"],
        "bases": [
            ("Bocina Bluetooth portátil", "20 W y resistencia al agua IPX7", 699),
            ("Bocina compacta de escritorio", "10 W y batería de 12 horas", 399),
            ("Bocina con radio FM", "Bluetooth y entrada USB", 499),
            ("Bocina para exteriores", "30 W y correa de transporte", 899),
            ("Bocina con luz LED", "Efectos RGB y sonido estéreo", 599),
        ],
    },
    {
        "id": "powerbanks",
        "nombre": "Power Banks",
        "descripcion": "Baterías portátiles y cargadores de respaldo",
        "prefijo": "PWB",
        "marcas": ["Anker", "Xiaomi", "Baseus", "Generica"],
        "bases": [
            ("Power bank de 10,000 mAh", "Carga rápida de 22.5 W y doble salida", 499),
            ("Power bank de 20,000 mAh", "Pantalla digital y 30 W PD", 799),
            ("Power bank magnético de 5,000 mAh", "Compatible con Magsafe", 599),
            ("Power bank solar de 15,000 mAh", "Resistente al agua y linterna integrada", 899),
            ("Power bank slim de 10,000 mAh", "Diseño ultra delgado y USB-C", 449),
        ],
    },
    {
        "id": "adaptadores",
        "nombre": "Adaptadores",
        "descripcion": "Hubs, convertidores y adaptadores de viaje",
        "prefijo": "ADA",
        "marcas": ["Ugreen", "Baseus", "Anker"],
        "bases": [
            ("Adaptador USB-C a HDMI", "4K a 60 Hz y HDR", 299),
            ("Hub USB-C 6 en 1", "HDMI, USB 3.0 y lector SD", 599),
            ("Adaptador USB-C a jack 3.5 mm", "DAC integrado y sonido Hi-Fi", 149),
            ("Adaptador OTG USB-C", "Compatible con teclado y memoria", 99),
            ("Adaptador de viaje universal", "Enchufe intercambiable y USB dual", 349),
        ],
    },
    {
        "id": "soportes",
        "nombre": "Soportes",
        "descripcion": "Soportes para celular, tablet y laptop",
        "prefijo": "SOP",
        "marcas": ["Ugreen", "Baseus", "Generica"],
        "bases": [
            ("Soporte para celular de escritorio", "Ángulo ajustable y base antideslizante", 199),
            ("Soporte magnético para auto", "Montaje en rejilla y rotación 360", 249),
            ("Soporte para bicicleta", "Sujeción reforzada y silicona antishock", 299),
            ("Base para laptop", "Aluminio plegable y ventilación", 499),
            ("Soporte para tablet", "Brazos ajustables y rotación", 399),
        ],
    },
    {
        "id": "memorias",
        "nombre": "Memorias",
        "descripcion": "Memorias microSD, USB y lectores",
        "prefijo": "MEM",
        "marcas": ["Kingston", "Samsung", "SanDisk", "Generica"],
        "bases": [
            ("Memoria microSD de 64 GB", "Clase 10 y adaptador SD", 199),
            ("Memoria microSD de 128 GB", "UHS-I y velocidad de 100 MB/s", 349),
            ("Memoria USB de 64 GB", "USB 3.0 y diseño metálico", 249),
            ("Memoria USB de 128 GB", "Doble conector USB-C y USB-A", 399),
            ("Lector de tarjetas USB-C", "Compatible con SD y microSD", 199),
        ],
    },
]

marcas = sorted({
    marca
    for categoria in categorias
    for marca in categoria["marcas"]
})

# Crear categorías y marcas
batch = db.batch()

for categoria in categorias:
    batch.set(db.collection("categorias").document(categoria["id"]), {
        "nombre": categoria["nombre"],
        "descripcion": categoria["descripcion"],
        "activa": True,
    })

for marca in marcas:
    marca_id = marca.lower().replace(" ", "-")
    batch.set(db.collection("marcas").document(marca_id), {
        "nombre": marca,
    })

batch.commit()
print(f"Categorías creadas: {len(categorias)}")
print(f"Marcas creadas: {len(marcas)}")

# Crear productos
random.seed(20261211)
contador = 0
batch = db.batch()

for categoria in categorias:
    for base_index, (nombre_base, caracteristica, precio_base) in enumerate(categoria["bases"]):
        for color_index, color in enumerate(colores):
            contador += 1
            codigo = f"{categoria['prefijo']}-{contador:03d}"
            nombre = f"{nombre_base} - {color}"
            descripcion = f"{caracteristica}. Acabado en color {color.lower()}."

            marca = categoria["marcas"][(base_index + color_index) % len(categoria["marcas"])]
            marca_id = marca.lower().replace(" ", "-")

            precio = float(precio_base + color_index * 10)
            cantidad = random.randint(0, 40)
            minimo = 3

            if cantidad == 0:
                disponibilidad = "agotado"
            elif cantidad <= minimo:
                disponibilidad = "pocas"
            else:
                disponibilidad = "disponible"

            producto_ref = db.collection("productos").document(codigo)
            existencia_ref = db.collection("existencias").document(codigo)
            publico_ref = db.collection("catalogo_publico").document(codigo)

            batch.set(producto_ref, {
                "codigo": codigo,
                "nombre": nombre,
                "descripcion": descripcion,
                "id_categoria": categoria["id"],
                "id_marca": marca_id,
                "precio_venta": precio,
                "existencia_minima": minimo,
                "visible_web": True,
                "activo": True,
                "fecha_registro": firestore.SERVER_TIMESTAMP,
            })

            batch.set(existencia_ref, {
                "cantidad_actual": cantidad,
                "fecha_actualizacion": firestore.SERVER_TIMESTAMP,
            })

            batch.set(publico_ref, {
                "codigo": codigo,
                "nombre": nombre,
                "descripcion": descripcion,
                "categoria": categoria["nombre"],
                "marca": marca,
                "precio": precio,
                "disponibilidad": disponibilidad,
                "actualizado": firestore.SERVER_TIMESTAMP,
            })

            if contador % 100 == 0:
                batch.commit()
                batch = db.batch()
                print(f"Productos creados: {contador}")

batch.commit()
print(f"Total de productos creados: {contador}")
print("Proceso terminado correctamente")
