def ver_estadisticas(tareas):
    total = len(tareas)
    completadas = sum(1 for t in tareas if t ["completada"])
    pendientes = total - completadas

    if total == 0:
        porcentaje = 0
    else:
        porcentaje = round((completadas / total) * 100)

    print("\n--- ESTADISTICA ---")
    print(f"Total de tareas: {total}")
    print(f"Completadas: {completadas}")
    print(f"Pendientes: {pendientes}")
    print(f"Progreso: {porcentaje:.2f}%")