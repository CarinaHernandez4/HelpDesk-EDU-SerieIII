"""
servicios.py - Operaciones sobre la lista de tickets (logica de negocio).
"""

ESTADOS_VALIDOS = ["Open", "In Progress", "Resolved", "Closed", "Cancelled"]


def registrar_ticket(tickets, ticket):
    """Agrega un ticket a la lista de tickets."""
    tickets.append(ticket)
    print(f"Ticket #{ticket.id_ticket} registrado.")


def listar_tickets(tickets):
    """Imprime todos los tickets registrados."""
    if len(tickets) == 0:
        print("No hay tickets registrados.")
        return
    for ticket in tickets:
        print(ticket)


def buscar_ticket(tickets, id_ticket):
    """Busca un ticket por id y lo devuelve, o None si no existe."""
    for ticket in tickets:
        if ticket.id_ticket == id_ticket:
            return ticket
    return None


def asignar_tecnico(tickets, id_ticket, tecnico):
    """Asigna un tecnico a un ticket existente, validando su rol."""
    ticket = buscar_ticket(tickets, id_ticket)
    if ticket is None:
        print(f"Error: no existe el ticket #{id_ticket}.")
        return
    if tecnico.rol != "technician":
        print(f"Error: {tecnico.nombre} no tiene rol 'technician'.")
        return
    ticket.tecnico = tecnico
    print(f"Tecnico {tecnico.nombre} asignado al ticket #{id_ticket}.")


def cambiar_estado(tickets, id_ticket, nuevo_estado):
    """Cambia el estado de un ticket existente, validando contra ESTADOS_VALIDOS."""
    ticket = buscar_ticket(tickets, id_ticket)
    if ticket is None:
        print(f"Error: no existe el ticket #{id_ticket}.")
        return
    if nuevo_estado not in ESTADOS_VALIDOS:
        print(f"Error: estado invalido. Use uno de {ESTADOS_VALIDOS}")
        return
    ticket._status = nuevo_estado
    print(f"Ticket #{id_ticket} cambiado a '{nuevo_estado}'.")
