# Consumo de API y Normalización de Datos (Python)

## 📌 Descripción
Script en Python que consume una API pública, valida la respuesta, procesa datos en formato JSON, normaliza la información y la exporta a un archivo local.

## 🛠️ Tecnologías
- Python 3
- requests
- JSON

## 🚀 Funcionalidad
- Consume una API pública usando HTTP GET
- Valida el status code de la respuesta
- Extrae y normaliza datos relevantes
- Maneja errores básicos
- Exporta los datos a un archivo JSON

## 📂 Estructura del proyecto
api_users_project/
├── main.py
├── requirements.txt
├── README.md
└── usuarios_api.json

## ▶️ Cómo ejecutar
```bash
pip install -r requirements.txt
python main.py
