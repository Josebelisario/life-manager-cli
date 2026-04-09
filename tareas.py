def mostrar_tareas(tareas):
    if len(tareas) == 0:
        print("No hay tareas aún.")
    else:
        print("\n--- TUS TAREAS ---")
        for i, tarea in enumerate(tareas, start=1):
            estado = "[x]" if tarea["completada"] else "[ ]"
            print(f"{i}. {estado} {tarea['texto']}")


def agregar_tarea(tareas):
    tarea = input("Escribe la tarea: ").strip().capitalize()

    if tarea == "":
        print("No puedes agregar una tarea vacía.")

    elif tarea.lower() in [t["texto"].lower() for t in tareas]:
        print("Esa tarea ya existe.")

    else:
        tareas.append({
            "texto": tarea,
            "completada": False
        })
        print("✅ Tarea agregada correctamente.")


def completar_tarea(tareas):
    mostrar_tareas(tareas)

    if len(tareas) == 0:
        return

    try:
        numero = int(input("Número de tarea a completar: "))

        if 1 <= numero <= len(tareas):
            tarea = tareas[numero - 1]

            if tarea["completada"]:
                print("⚠️ Esa tarea ya está completada.")
            else:
                tarea["completada"] = True
                print("✅ Tarea completada.")
        else:
            print("Número inválido.")

    except ValueError:
        print("Debes ingresar un número válido.")


def eliminar_tarea(tareas):
    mostrar_tareas(tareas)

    if len(tareas) == 0:
        return

    try:
        entrada = input("Número de tarea a eliminar: ").strip()
        numero = int(entrada)

        if 1 <= numero <= len(tareas):
            tarea_eliminada = tareas[numero - 1]["texto"]

            confirmacion = input(
                f"¿Seguro que quieres eliminar '{tarea_eliminada}'? (s/n): "
            ).strip().lower()

            if confirmacion in ["s", "si", "sí"]:
                del tareas[numero - 1]
                print("🗑️ Tarea eliminada.")
            else:
                print("Cancelado.")
        else:
            print("Número fuera de rango.")

    except ValueError:
        print("Debes ingresar un número válido.")


def buscar_tareas(tareas):
    palabra = input("Buscar: ").strip().lower()

    resultados = [
        t for t in tareas
        if palabra in t["texto"].lower()
    ]

    if not resultados:
        print("No se encontraron tareas.")
    else:
        print("\n--- RESULTADOS ---")
        for i, tarea in enumerate(resultados, start=1):
            estado = "[x]" if tarea["completada"] else "[ ]"
            print(f"{i}. {estado} {tarea['texto']}")