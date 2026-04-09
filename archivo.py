import json 

def guardar_tareas(tareas):
    with open("tareas.json", "w", encoding="utf-8") as archivo:
        json.dump(tareas, archivo, indent=4)

def cargar_tareas():
    try:
        with open ("tareas.json", "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []
    
    except json.JSONDecodeError:
        print("El archivo esta dañado, se iniciara vacio.")
        return []