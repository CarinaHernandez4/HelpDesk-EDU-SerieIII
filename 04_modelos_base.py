"""
Ejercicio 4 - Esqueletos Python consistentes con el diagrama UML
Semanas 3 y 4: Relaciones entre clases (asociacion, agregacion, composicion).
No incluye persistencia ni frameworks, solo la estructura del dominio.
"""


class User:
    def __init__(self, id_user, nombre, email, rol):
        self.id_user = id_user
        self.nombre = nombre
        self.email = email
        self.rol = rol

    def __str__(self):
        return f"User(#{self.id_user}) {self.nombre} - {self.rol}"


class Ticket:
    def __init__(self, id_ticket, titulo, solicitante, tecnico=None):
        self.id_ticket = id_ticket
        self.titulo = titulo
        self.solicitante = solicitante          # User "1" -- "0..*" Ticket
        self.tecnico = tecnico                  # User "0..1" -- "0..*" Ticket
        self._status = "Open"
        self.comments = []                      # Ticket "1" *-- "0..*" Comment
        self.history = []                       # Ticket "1" *-- "0..*" History

    def agregar_comentario(self, comment):
        self.comments.append(comment)

    def agregar_evento(self, history):
        self.history.append(history)


class Comment:
    """Parte de la composicion: no existe sin un Ticket (el todo)."""
    def __init__(self, id_comment, texto, autor):
        self.id_comment = id_comment
        self.texto = texto
        self.autor = autor


class History:
    """Parte de la composicion: registra eventos del ciclo de vida del Ticket."""
    def __init__(self, id_history, evento):
        self.id_history = id_history
        self.evento = evento


class Article:
    """Se asocia a un User (autor) pero mantiene identidad independiente."""
    def __init__(self, id_article, titulo, contenido, autor):
        self.id_article = id_article
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor          # User "1" -- "0..*" Article


if __name__ == "__main__":
    solicitante = User(1, "Sindi Acabal", "sindi@umg.edu.gt", "requester")
    tecnico = User(2, "Carlos Ramirez", "carlos@umg.edu.gt", "technician")

    ticket = Ticket(1, "Impresora no responde", solicitante, tecnico)
    ticket.agregar_comentario(Comment(1, "Se reviso el cable de red.", tecnico))
    ticket.agregar_evento(History(1, "Ticket creado"))

    articulo = Article(1, "Como reiniciar la impresora", "Pasos basicos...", tecnico)

    print(ticket.titulo, "-", ticket.solicitante.nombre, "-", ticket.tecnico.nombre)
    print("Comentarios:", [c.texto for c in ticket.comments])
    print("Historial:", [h.evento for h in ticket.history])
    print("Articulo publicado por:", articulo.autor.nombre)
