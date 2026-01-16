import json
from typing import List, Dict
import csv

POSICIONES = {
    1: "Portero",
    2: "Defensa",
    3: "Centrocampista",
    4: "Delantero"
}

def cargar_datos(ruta: str = "data/plantilla.json") -> List[Dict]:
    """
    Carga la plantilla desde un archivo JSON.

    :param ruta: Ruta del archivo JSON.
    :return: Lista de jugadores (cada jugador es un diccionario).
    """

    try:
        with open(ruta, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def guardar_datos(plantilla: List[Dict], ruta: str = "data/plantilla.json") -> None:
    """
    Guarda la plantilla en un archivo JSON.

    :param plantilla: Lista de jugadores.
    :param ruta: Ruta del archivo JSON.
    """
        
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(plantilla, f, indent=4, ensure_ascii=False)

def añadir_jugador(plantilla: list, jugador: dict) -> None:
    """
    Añade un jugador a la plantilla y ordena la lista por dorsal.

    :param plantilla: Lista de jugadores.
    :param jugador: Diccionario con datos del jugador.
    """

    plantilla.append(jugador)
    plantilla.sort(key=lambda x: x["dorsal"])

def eliminar_jugador(plantilla: List[Dict], dorsal: int) -> bool:
    """
    Elimina un jugador según su dorsal.

    :param plantilla: Lista de jugadores.
    :param dorsal: Dorsal del jugador a eliminar.
    :return: True si se eliminó, False si no se encontró.
    """
        
    for j in plantilla:
        if j["dorsal"] == dorsal:
            plantilla.remove(j)
            return True
    return False

def modificar_jugador(plantilla: list, dorsal: int, nuevo: dict) -> bool:
    """
    Modifica un jugador según su dorsal y ordena la plantilla.

    :param plantilla: Lista de jugadores.
    :param dorsal: Dorsal del jugador a modificar.
    :param nuevo: Diccionario con los nuevos datos.
    :return: True si se modificó, False si no se encontró.
    """

    for i, j in enumerate(plantilla):
        if j["dorsal"] == dorsal:
            plantilla[i] = nuevo
            plantilla.sort(key=lambda x: x["dorsal"])
            return True
    return False

def buscar_jugador(plantilla: List[Dict], dorsal: int) -> Dict:
    """
    Busca un jugador por dorsal.

    :param plantilla: Lista de jugadores.
    :param dorsal: Dorsal a buscar.
    :return: Diccionario del jugador si se encuentra, None si no.
    """

    for j in plantilla:
        if j["dorsal"] == dorsal:
            return j
    return None

def ordenar_plantilla_por_dorsal(plantilla: list) -> list:
    """
    Devuelve la plantilla ordenada por dorsal.

    :param plantilla: Lista de jugadores.
    :return: Nueva lista ordenada por dorsal.
    """

    return sorted(plantilla, key=lambda j: j["dorsal"])

def estadisticas_por_posicion(plantilla: list) -> dict:
    """
    Calcula la cantidad de jugadores por posición.

    :param plantilla: Lista de jugadores.
    :return: Diccionario con posiciones como claves y cantidad como valores.
    """

    contador = {"Portero": 0, "Defensa": 0, "Centrocampista": 0, "Delantero": 0}
    for jugador in plantilla:
        pos = jugador.get("posicion")
        if pos in contador:
            contador[pos] += 1
    return contador

def exportar_csv(plantilla: list, archivo="plantilla.csv") -> None:
    """
    Exporta la plantilla a un archivo CSV.

    :param plantilla: Lista de jugadores.
    :param archivo: Ruta del archivo CSV.
    """
    
    if not plantilla:
        print("No hay jugadores para exportar.")
        return
    campos = ["dorsal", "nombre", "edad", "posicion", "nacionalidad", "fecha_alta"]
    try:
        with open(archivo, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=campos)
            writer.writeheader()
            for jugador in plantilla:
                writer.writerow(jugador)
        print(f"Plantilla exportada a {archivo} correctamente.")
    except IOError:
        print("Error al exportar la plantilla.")
