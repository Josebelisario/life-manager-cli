from tareas import (
    mostrar_tareas,
    agregar_tarea,
    completar_tarea,
    eliminar_tarea,
    buscar_tareas
)

from archivo import (
    guardar_tareas,
    cargar_tareas
)

from utils import ver_estadisticas

import os

def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")

def pausar():
    input("\nPresiona Enter para continuar...")



def mostrar_menu(tareas):
    print("\n" + "="*35)
    print("📋  LIFE MANAGER")
    print("="*35)
    print(f"1. Ver tareas ({len(tareas)})")
    print("2. Agregar tarea")
    print("3. Salir")
    print("4. Ver estadísticas")
    print("5. Completar tarea")
    print("6. Eliminar tarea")
    print("7. Buscar tarea")
    print("="*35)




def main():
    tareas = cargar_tareas()

    while True:
        limpiar_pantalla()
        mostrar_menu(tareas)

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            mostrar_tareas(tareas)
            pausar()

        elif opcion == "2":
            agregar_tarea(tareas)
            guardar_tareas(tareas)
            pausar()

        elif opcion == "3":
            print("👋 Saliendo del programa...")
            break

        elif opcion == "4":
            ver_estadisticas(tareas)
            pausar()

        elif opcion == "5":
            completar_tarea(tareas)
            guardar_tareas(tareas)
            pausar()

        elif opcion == "6":
            eliminar_tarea(tareas)
            guardar_tareas(tareas)
            pausar()

        elif opcion == "7":
            buscar_tareas(tareas)
            pausar()

        else:
            print("⚠️ Opción inválida, intenta de nuevo.")


if __name__ == "__main__":
    main()
