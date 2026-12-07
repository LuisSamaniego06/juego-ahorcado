# Juego del Ahorcado

Autor: Luis Alejandro Samaniego Aguirre. Ingeniería en Ciberseguridad, UIDE.

Juego de consola en Python: adivina una palabra en español con 6 intentos.

## Cómo ejecutar

Requiere Python 3. Desde la carpeta del código: `python ahorcado.py`

## Arquitectura

| Capa | Archivo | Función |
|---|---|---|
| Interfaz | `ahorcado.py` | Pide datos y muestra resultados |
| Lógica | `logica.py` | Reglas del juego |
| Datos | `datos.py` | Palabras, pistas e intentos |

Diagramas: [diagramas/diagramas_de_flujo.md](diagramas/diagramas_de_flujo.md)

## Evidencia: ¿sirven los diagramas de flujo?

- Shneiderman, Mayer, McKay y Heller (1977), en experimentos controlados, no mostraron diferencias estadísticamente significativas entre usar o no diagramas detallados. https://doi.org/10.1145/359605.359610
- Scanlan (1989) concluyó que los diagramas de flujo estructurados ayudan a comprender algoritmos mejor que el pseudocódigo. https://doi.org/10.1109/52.35587

Cuestionamiento: no miden lo mismo. El primero estudia diagramas detallados como ayuda al programar; el segundo compara dos formas de describir un algoritmo. Además, ambos son estudios antiguos y no usan Python.

## Mi posición

Un diagrama de flujo es útil para planificar las decisiones y bucles antes de programar, siempre que sea breve y se actualice con el código. Límite: en programas grandes puede volverse difícil de leer y mantener.

## Alternativas consideradas

| Decisión | Alternativa | Motivo de la elección |
|---|---|---|
| Consola | Interfaz gráfica (Tkinter) | Permite concentrarse en la lógica |
| Lista en `datos.py` | Archivo de texto o base de datos | Suficiente para pocas palabras |
| Funciones | Clases | Corresponde al nivel actual del curso |
| Diagrama de flujo | Pseudocódigo | Muestra visualmente decisiones y repeticiones |

## Innovación

- Con `?` el jugador revela una letra a cambio de un intento: decide entre arriesgar o pagar.
- Marcador de partidas ganadas y perdidas.
- Acepta mayúsculas y tildes sin penalizar.

## Conclusiones (en orden de importancia)

1. Separar en capas permite cambiar las palabras sin tocar las reglas.
2. Validar la entrada evita que un error de escritura cueste un intento.
3. Los diagramas facilitan explicar el programa, pero deben coincidir con el código.

Pendiente de mejora: categorías, niveles de dificultad y guardar el marcador.

## Estilo del código

Se usa como guía PEP 8 (https://peps.python.org/pep-0008/). La propia guía admite excepciones cuando seguirla reduce la legibilidad. PEP 8 recomienda comentarios en inglés si el código puede ser leído por personas que no hablan español; aquí van en español porque el público es el curso.

## Videos

- [Video 1](https://drive.google.com/file/d/1Ms7UOjmlUWp1NbRlOH6E0QJo_TthuL8K/view?usp=sharing)
- [Video 2](https://drive.google.com/file/d/1-fWsw_GIYK_0GbX2itYUB-IwxA6FinaM/view?usp=sharing)
