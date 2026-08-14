# 05_helpdesk_app

Miniaplicación HelpDesk EDU organizada por módulos (Semana 5).

## Estructura

```
05_helpdesk_app/
├── modelos.py     # Clases Usuario y Ticket (sin lógica de menú)
├── servicios.py   # registrar_ticket, listar_tickets, buscar_ticket,
│                  # asignar_tecnico, cambiar_estado
├── main.py        # Punto de entrada: importa modelos y servicios
└── README.md
```

## Cómo ejecutar

Desde la terminal integrada de VS Code, parado dentro de esta carpeta:

```bash
cd 05_helpdesk_app
python main.py
```

## Flujo de prueba incluido

1. Se crea un usuario solicitante y un usuario técnico.
2. Se registra un ticket.
3. Se asigna el técnico al ticket.
4. Se cambia el estado del ticket a "In Progress".
5. Se lista el ticket final con todos sus datos.
