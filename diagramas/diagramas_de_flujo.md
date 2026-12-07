# Diagramas de flujo

## 1. Programa principal (`main`)

```mermaid
flowchart TD
    A([Inicio]) --> B["ganadas = 0, perdidas = 0"]
    B --> C[Jugar partida]
    C --> D{"¿Ganó?"}
    D -- Sí --> E["ganadas + 1"]
    D -- No --> F["perdidas + 1"]
    E --> G[/Mostrar marcador/]
    F --> G
    G --> H[/"Leer: ¿otra vez?"/]
    H --> I{"¿Respuesta = s?"}
    I -- Sí --> C
    I -- No --> J([Fin])
```

## 2. Partida (`jugar_partida`)

```mermaid
flowchart TD
    A([Inicio]) --> B["Elegir palabra, intentos = 6"]
    B --> C{"¿intentos > 0?"}
    C -- No --> P[/Perdiste/] --> R([Devolver Falso])
    C -- Sí --> D[/Mostrar dibujo y palabra oculta/]
    D --> E[/Leer entrada/]
    E --> F{"¿Es ?"}
    F -- Sí --> G{"¿intentos = 1?"}
    G -- Sí --> C
    G -- No --> H["Revelar letra, intentos - 1"]
    F -- No --> I{"¿Letra válida y nueva?"}
    I -- No --> C
    I -- Sí --> J["Guardar letra"]
    J --> K{"¿Está en la palabra?"}
    K -- No --> L["intentos - 1"]
    K -- Sí --> M{"¿Palabra completa?"}
    H --> M
    L --> M
    M -- No --> C
    M -- Sí --> N[/Ganaste/] --> O([Devolver Verdadero])
```
