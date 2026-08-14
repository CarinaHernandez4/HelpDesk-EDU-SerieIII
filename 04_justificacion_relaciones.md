# Justificación de relaciones - HelpDesk EDU

## User "1" -- "0..*" Ticket (solicitante) — Asociación
Un usuario puede registrar cero o muchos tickets, y cada ticket tiene exactamente un solicitante. Ambos objetos conservan su identidad de forma independiente: si se elimina un ticket, el usuario sigue existiendo.

## User "0..1" -- "0..*" Ticket (técnico) — Asociación
El técnico asignado es opcional (0..1), ya que un ticket puede permanecer sin asignar. Un técnico puede atender muchos tickets a la vez.

## Ticket "1" *-- "0..*" Comment — Composición
Un comentario no tiene sentido ni existencia fuera de su ticket. Si el ticket se elimina, sus comentarios desaparecen con él. Por eso el rombo negro se coloca del lado de Ticket (el todo).

## Ticket "1" *-- "0..*" History — Composición
El historial de eventos pertenece exclusivamente a un ticket y se destruye junto con él, igual que Comment.

## User "1" -- "0..*" Article — Asociación
Un usuario (con rol técnico) puede publicar artículos de la base de conocimiento, pero un artículo no depende del ciclo de vida del usuario: puede reasignarse de autor sin destruirse.
