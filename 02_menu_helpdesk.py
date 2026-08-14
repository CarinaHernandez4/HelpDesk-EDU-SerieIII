"""
Ejercicio 2 - Menu modular de tickets en memoria
Semana 1: Refactorizacion del registro anterior como programa modular.
"""

tickets = []


def pedir_opcion():
    """Muestra el menu y devuelve la opcion elegida por el usuario."""
    print("\n=== Menu HelpDesk EDU ===")
    print("1. Registrar ticket")
    print("2. Listar tickets")
    print("3. Buscar por solicitante")
    print("4. Resumen por prioridad")
    print("5. Salir")
    return input("Elija una opcion: ").strip()


def registrar_ticket():
    """Solicita datos basicos de un ticket y lo agrega a la lista con append()."""
    numero = len(tickets) + 1
    solicitante = input("Solicitante: ").strip()
    titulo = input("Titulo: ").strip()
    prioridad = input("Prioridad (Low/Medium/High/Critical): ").strip().capitalize()

    ticket = {
        "numero": numero,
        "solicitante": solicitante,
        "titulo": titulo,
        "prioridad": prioridad,
        "status": "Open",
    }
    tickets.append(ticket)
    print(f"Ticket #{numero} registrado correctamente.")


def listar_tickets():
    """Recorre la lista de tickets con for e imprime cada uno."""
    if len(tickets) == 0:
        print("No hay tickets registrados todavia.")
        return
    for ticket in tickets:
        print(f"#{ticket['numero']} - {ticket['titulo']} - {ticket['solicitante']} - {ticket['prioridad']} - {ticket['status']}")


def buscar_por_solicitante():
    """Busca tickets cuyo solicitante coincida, sin distinguir mayusculas/minusculas."""
    nombre = input("Nombre del solicitante a buscar: ").strip().lower()
    encontrados = [t for t in tickets if t["solicitante"].lower() == nombre]

    if len(encontrados) == 0:
        print("No se encontraron tickets para ese solicitante.")
        return
    for ticket in encontrados:
        print(f"#{ticket['numero']} - {ticket['titulo']} - {ticket['prioridad']} - {ticket['status']}")


def mostrar_resumen():
    """Muestra el conteo de tickets agrupados por prioridad."""
    conteo = {}
    for ticket in tickets:
        prioridad = ticket["prioridad"]
        conteo[prioridad] = conteo.get(prioridad, 0) + 1

    print("\n--- Resumen por prioridad ---")
    for prioridad, cantidad in conteo.items():
        print(f"{prioridad}: {cantidad}")


def ejecutar_menu():
    """Bucle principal del menu: controla las opciones con while e if/elif/else."""
    opcion = ""
    while opcion != "5":
        opcion = pedir_opcion()
        if opcion == "1":
            registrar_ticket()
        elif opcion == "2":
            listar_tickets()
        elif opcion == "3":
            buscar_por_solicitante()
        elif opcion == "4":
            mostrar_resumen()
        elif opcion == "5":
            print("Saliendo del programa. Hasta pronto.")
        else:
            print("Opcion invalida, intente de nuevo.")


if __name__ == "__main__":
    ejecutar_menu()
