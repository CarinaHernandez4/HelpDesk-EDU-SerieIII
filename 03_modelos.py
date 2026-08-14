"""
Ejercicio 3 - Modelo orientado a objetos
Semana 2: Clase, objeto, __init__, self, atributos, metodos, __str__.
"""


class Usuario:
    def __init__(self, id_usuario, nombre, email, rol):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.email = email
        self.rol = rol

    def __str__(self):
        return f"Usuario(#{self.id_usuario}) {self.nombre} - {self.rol} - {self.email}"


ESTADOS_VALIDOS = ["Open", "In Progress", "Resolved", "Closed", "Cancelled"]


class Ticket:
    def __init__(self, id_ticket, titulo, categoria, prioridad, solicitante):
        self.id_ticket = id_ticket
        self.titulo = titulo
        self.categoria = categoria
        self.prioridad = prioridad
        self.solicitante = solicitante
        self.tecnico = None
        self._status = "Open"

    def __str__(self):
        tecnico_nombre = self.tecnico.nombre if self.tecnico else "Sin asignar"
        return (f"Ticket(#{self.id_ticket}) {self.titulo} | {self.categoria}/{self.prioridad} "
                f"| Solicitante: {self.solicitante.nombre} | Tecnico: {tecnico_nombre} | Estado: {self._status}")

    def cambiar_estado(self, nuevo_estado):
        """Cambia el estado del ticket validando contra ESTADOS_VALIDOS."""
        if nuevo_estado in ESTADOS_VALIDOS:
            self._status = nuevo_estado
            print(f"Ticket #{self.id_ticket} cambiado a estado '{nuevo_estado}'.")
        else:
            print(f"Error: '{nuevo_estado}' no es un estado valido. Use uno de {ESTADOS_VALIDOS}")

    def asignar_tecnico(self, tecnico):
        """Asigna un tecnico al ticket, validando que su rol sea 'technician'."""
        if tecnico.rol != "technician":
            print(f"Error: {tecnico.nombre} no tiene rol 'technician', no puede asignarse.")
            return
        self.tecnico = tecnico
        print(f"Tecnico {tecnico.nombre} asignado al ticket #{self.id_ticket}.")


if __name__ == "__main__":
    # Creacion de dos usuarios
    solicitante1 = Usuario(1, "Sindi Acabal", "sindi@umg.edu.gt", "requester")
    tecnico1 = Usuario(2, "Carlos Ramirez", "carlos@umg.edu.gt", "technician")

    # Creacion de tres tickets almacenados en una lista de objetos
    tickets = [
        Ticket(1, "Impresora no responde", "Hardware", "High", solicitante1),
        Ticket(2, "No abre el correo", "Software", "Medium", solicitante1),
        Ticket(3, "Red lenta en el laboratorio", "Network", "Critical", solicitante1),
    ]

    print("=== Tickets antes de cambios ===")
    for t in tickets:
        print(t)

    # Prueba minima: asignar tecnico, cambiar a In Progress y estado invalido
    tickets[0].asignar_tecnico(tecnico1)
    tickets[0].cambiar_estado("In Progress")
    tickets[0].cambiar_estado("Estado_Inventado")

    print("\n=== Tickets despues de cambios ===")
    for t in tickets:
        print(t)
