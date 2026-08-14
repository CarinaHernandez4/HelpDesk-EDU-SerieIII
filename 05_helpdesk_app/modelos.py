"""
modelos.py - Clases del dominio HelpDesk EDU (sin logica de menu).
"""


class Usuario:
    def __init__(self, id_usuario, nombre, rol):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.rol = rol

    def __str__(self):
        return f"Usuario(#{self.id_usuario}) {self.nombre} - {self.rol}"


class Ticket:
    def __init__(self, id_ticket, titulo, prioridad, solicitante):
        self.id_ticket = id_ticket
        self.titulo = titulo
        self.prioridad = prioridad
        self.solicitante = solicitante
        self.tecnico = None
        self._status = "Open"

    def __str__(self):
        tecnico_nombre = self.tecnico.nombre if self.tecnico else "Sin asignar"
        return (f"Ticket(#{self.id_ticket}) {self.titulo} | {self.prioridad} "
                f"| Solicitante: {self.solicitante.nombre} | Tecnico: {tecnico_nombre} | Estado: {self._status}")
