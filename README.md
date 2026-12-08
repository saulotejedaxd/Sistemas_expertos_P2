# Sistemas Expertos — Saulo Jaziel Tejeda Valle

**CETI · Registro 23310404 · Python**

Repositorio académico para el desarrollo de un sistema experto basado en lógica proposicional. El proyecto permite registrar hechos y reglas en español, analizar su consistencia mediante árboles semánticos y demostrar conclusiones mediante mecanismos de inferencia.

## Versiones

| Carpeta | Contenido |
|---|---|
| [`version_1/`](version_1/) | Desarrollo inicial del analizador. |
| [`version_2/`](version_2/) | Evolución del análisis de reglas. |
| [`version_final/`](version_final/) | Versión final del segundo parcial. |
| [`3er-parcial/`](3er-parcial/) | Extensión con encadenamientos hacia adelante y atrás e interfaz de voz. |

## Tercer parcial

La extensión incorpora derivación de hechos, demostración de metas, trazas explicativas y entrada y salida de voz. Se conservan el analizador proposicional, el árbol semántico y la base de conocimiento del segundo parcial.

**[Documentación técnica, instalación y pruebas del tercer parcial](3er-parcial/README.md)**

### Ejecución rápida en Windows

Con Python 3.13 instalado, abrir una consola dentro de `3er-parcial/` y ejecutar:

```bat
py -3.13 -m pip install -r requirements-voz.txt
py -3.13 p3_saulo.py
```

Para utilizar una base de demostración independiente:

```bat
py -3.13 p3_saulo.py --demo
```

Las instrucciones completas de los encadenamientos, el uso del micrófono, los ejemplos y las pruebas se encuentran en el README del tercer parcial.
