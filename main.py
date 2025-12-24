import requests
import json

URL = "https://jsonplaceholder.typicode.com/users"


def obtener_usuarios():
    respuesta = requests.get(URL)

    if respuesta.status_code == 200:
        return respuesta.json()
    else:
        print("Error al consumir la API")
        return []


def limpiar_usuarios(usuarios):
    usuarios_limpios = []

    for usuario in usuarios:
        try:
            usuarios_limpios.append({
                "nombre": usuario["name"],
                "email": usuario["email"],
                "ciudad": usuario["address"]["city"]
            })
        except KeyError:
            continue

    return usuarios_limpios


def guardar_json(datos, archivo):
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)


def main():
    usuarios = obtener_usuarios()
    usuarios_limpios = limpiar_usuarios(usuarios)
    guardar_json(usuarios_limpios, "usuarios_api.json")
    print(f"Usuarios guardados: {len(usuarios_limpios)}")


if __name__ == "__main__":
    main()
