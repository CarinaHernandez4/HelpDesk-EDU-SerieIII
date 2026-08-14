# Serie III - HelpDesk EDU (Preparación Primer Parcial)

Repositorio con la resolución de la Serie III (práctica en Visual Studio Code) del examen de preparación de Programación II.

## Contenido

| Ejercicio | Archivo(s) | Tema |
|---|---|---|
| 1 | `01_registro_ticket.py` | Registro de un ticket por consola (Semana 1) |
| 2 | `02_menu_helpdesk.py` | Menú modular de tickets en memoria (Semana 1) |
| 3 | `03_modelos.py` | Modelo orientado a objetos (Semana 2) |
| 4 | `04_modelo_helpdesk.puml`, `04_modelos_base.py`, `04_justificacion_relaciones.md` | UML y relaciones del dominio (Semanas 3 y 4) |
| 5 | `05_helpdesk_app/` (`modelos.py`, `servicios.py`, `main.py`) | Miniaplicación por módulos (Semana 5) |

## Cómo ejecutar

Cada archivo se ejecuta desde la terminal integrada de Visual Studio Code:

```bash
python 01_registro_ticket.py
python 02_menu_helpdesk.py
python 03_modelos.py
cd 05_helpdesk_app
python main.py
```

## Casos probados por ejercicio

### Ejercicio 1 - `01_registro_ticket.py`
- Número de ticket inválido (texto) → el programa pide de nuevo sin romperse.
- Campo obligatorio vacío → se vuelve a solicitar.
- Registro completo válido → se muestra el resumen con `f-strings` y `status: Open`.

_(Aquí va el screenshot de la ejecución: `screenshots/ejercicio1.png`)_

### Ejercicio 2 - `02_menu_helpdesk.py`
- Se registraron 3 tickets desde el menú.
- Se buscó un ticket por solicitante (comparación sin distinguir mayúsculas/minúsculas).
- Se mostró el resumen por prioridad antes de salir.

_(Aquí va el screenshot de la ejecución: `screenshots/ejercicio2.png`)_

### Ejercicio 3 - `03_modelos.py`
- Se crearon 2 usuarios y 3 tickets como objetos.
- Se asignó un técnico y se cambió el estado a `In Progress`.
- Se intentó un estado inválido (`Estado_Inventado`) y el programa lo rechazó sin excepción no controlada.

_(Aquí va el screenshot de la ejecución: `screenshots/ejercicio3.png`)_

### Ejercicio 4 - UML y esqueletos
- El diagrama `04_modelo_helpdesk.puml` se renderizó en VS Code con la extensión PlantUML.
- Los rombos negros quedaron del lado de `Ticket` en las composiciones con `Comment` y `History`.
- `04_modelos_base.py` se ejecutó mostrando comentarios, historial y artículo asociados correctamente.

_(Aquí va el screenshot del diagrama renderizado: `screenshots/ejercicio4_diagrama.png`)_

### Ejercicio 5 - `05_helpdesk_app/`
- Ejecutado desde dentro de `05_helpdesk_app` con `python main.py`.
- Flujo completo sin errores de importación: registrar → asignar técnico → cambiar estado → listar.

_(Aquí va el screenshot de la ejecución: `screenshots/ejercicio5.png`)_

---

**Autor:** Sindi Carina Acabal Hernández — Carné 7590-21-6522 — Sección 3
**Curso:** Programación II — Universidad Mariano Gálvez de Guatemala
