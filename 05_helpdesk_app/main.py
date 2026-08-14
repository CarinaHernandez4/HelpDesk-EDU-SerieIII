"""
main.py - Punto de entrada de la miniaplicacion HelpDesk EDU.
Ejecutar con: python main.py (desde dentro de 05_helpdesk_app)
"""

from modelos import Usuario, Ticket
from servicios import registrar_ticket, listar_tickets, asignar_tecnico, cambiar_estado

tickets = []


def ejecutar_menu():
    """Flujo minimo: crea solicitante y tecnico, registra, asigna y cambia estado."""
    solicitante = Usuario(1, "Sindi Acabal", "requester")
    tecnico = Usuario(2, "Carlos Ramirez", "technician")

    ticket1 = Ticket(1, "Impresora no responde", "High", solicitante)
    registrar_ticket(tickets, ticket1)

    asignar_tecnico(tickets, 1, tecnico)
    cambiar_estado(tickets, 1, "In Progress")

    print("\n--- Listado final de tickets ---")
    listar_tickets(tickets)


if __name__ == "__main__":
    ejecutar_menu()
