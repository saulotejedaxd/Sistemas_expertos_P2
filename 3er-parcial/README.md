# Sistema experto con encadenamiento e interfaz de voz

**Proyecto de Sistemas Expertos · Tercer parcial**  
**Autor:** Saulo Jaziel Tejeda Valle · **Registro:** 23310404  
**Institución:** Centro de Enseñanza Técnica Industrial (CETI)  
**Lenguaje:** Python

## Descripción

Sistema de representación del conocimiento y razonamiento proposicional. A partir de hechos y reglas redactados en español, el programa identifica proposiciones simples, construye expresiones lógicas y permite analizar su consistencia mediante árboles semánticos.

Esta versión amplía el desarrollo del segundo parcial con dos mecanismos de inferencia y una interfaz de entrada y salida por voz. El análisis lógico es determinista y utiliza reglas formales; el reconocimiento de voz se realiza mediante un servicio externo.

## Funcionalidades

- Registro de hechos y reglas en español, con asignación y reutilización de átomos.
- Interpretación de negación (`¬`), conjunción (`∧`), disyunción (`∨`), implicación (`→`) y equivalencia (`↔`).
- Construcción y visualización de *tableaux* semánticos, con ramas abiertas o cerradas y modelos de verdad.
- **Encadenamiento hacia adelante:** deducción de consecuencias a partir de los hechos, mostrando las reglas disparadas y su orden.
- **Encadenamiento hacia atrás:** evaluación de una meta mediante hechos, reglas y submetas, con explicación de la derivación.
- Comprobación semántica SAT para conclusiones que no pueden obtenerse mediante el disparo directo de reglas.
- Dictado de hechos, reglas y metas, con confirmación de entrada y respuesta sintetizada por voz.
- Almacenamiento de la base de conocimiento en JSON y exportación de explicaciones.

## Requisitos

- Windows 10 u 11.
- Python **3.13 de 64 bits**, recomendado por compatibilidad con las bibliotecas de audio.
- Tkinter (incluido en la instalación habitual de Python para Windows).
- Micrófono, salida de audio e Internet para las funciones de reconocimiento de voz.

El razonamiento lógico y la visualización pueden utilizarse sin instalar las bibliotecas de audio.

## Instalación

1. Descargar y extraer el proyecto completo.
2. Abrir la carpeta `3er-parcial`, donde se encuentran `p3_saulo.py` y `requirements-voz.txt`.
3. Abrir una terminal en esa carpeta. En el Explorador de Windows puede escribirse `cmd` en la barra de direcciones.
4. Instalar las dependencias de audio:

```bat
py -3.13 -m pip install -r requirements-voz.txt
```

5. Verificar las importaciones:

```bat
py -3.13 -c "import speech_recognition, pyttsx3, pyaudio; print('Dependencias de voz disponibles')"
```

La verificación anterior comprueba las bibliotecas, no el funcionamiento de los dispositivos físicos. El reconocimiento de voz requiere una conexión a Internet.

## Ejecución

**Base de conocimiento del proyecto:**

```bat
py -3.13 p3_saulo.py
```

También puede iniciarse mediante `Iniciar_Saulo.bat`.

**Demostración independiente:**

```bat
py -3.13 p3_saulo.py --demo
```

O mediante `Demo_Saulo.bat`. Este modo utiliza `base_demo_saulo.json` y no sustituye la base principal `base_conocimiento_saulo.json`.

## Uso de los encadenamientos y la voz

En la pestaña **04 Inferencia + Voz (3P)**:

1. **Hacia adelante:** seleccionar `Encadenamiento hacia ADELANTE` para consultar los hechos conocidos y el orden de las deducciones.
2. **Hacia atrás:** escribir una meta reconocida por la base y seleccionar `Encadenamiento hacia ATRÁS` para mostrar la demostración y sus submetas.
3. **Dictado:** seleccionar `Dictar HECHO`, `Dictar REGLA` o `Dictar META`, según el tipo de entrada. Las nuevas reglas y hechos se confirman antes de guardarse.
4. **Respuesta hablada:** al reconocer una meta, el sistema consulta la base y reproduce el resultado. `Leer respuesta` permite repetir la síntesis.

La ventana también conserva las secciones **Base de conocimiento**, **Árbol semántico** y **Modelos**.

### Caso de demostración

La base `base_demo_saulo.json` incluye los hechos «Juan estudia» y «Juan entrega la tarea», además de reglas para aprobar el examen, recibir un certificado y graduarse.

- **Inferencia hacia adelante:** a partir de los hechos, se disparan las reglas `R3`, `R4` y `R5` hasta concluir que Juan puede graduarse.
- **Inferencia hacia atrás:** meta `Juan puede graduarse`; la explicación descompone el objetivo en condiciones previas hasta llegar a los hechos.
- **Consulta por voz:** al seleccionar `Dictar META`, pronunciar «Juan puede graduarse» para solicitar la demostración y escuchar el resultado.

## Pruebas automatizadas

Desde la carpeta `3er-parcial`:

```bat
py -3.13 -m unittest test_p3 -v
py -3.13 -m unittest test_conectores test_error_solo_si test_sistema test_voz_p3 -v
```

La batería incluida contiene **38 pruebas** que verifican el análisis lógico, los encadenamientos, la compatibilidad de la base y partes de la interfaz de voz mediante simulaciones. La captura del micrófono y la reproducción por bocinas deben comprobarse en el equipo de ejecución.

## Organización del código

| Archivo | Función |
|---|---|
| `saulo_sistema_experto.py` | Analizador, interfaz y árboles del segundo parcial. |
| `base_conocimiento_saulo.json` | Base principal de conocimiento. |
| `p3_saulo.py` | Punto de entrada de la versión extendida. |
| `inferencia_p3.py` | Encadenamiento y validación semántica. |
| `panel_p3.py` | Controles de inferencia y voz. |
| `voz_p3.py` | Reconocimiento y síntesis de voz. |
| `base_demo_saulo.json` | Datos de demostración independientes. |
| `test_*.py` | Pruebas automatizadas. |

## Alcance

El reconocimiento de expresiones en español sigue una gramática definida; las paráfrasis no se interpretan necesariamente como la misma proposición. Una meta puede resultar **demostrada**, **refutada** o **indeterminada**. Si la base es inconsistente, el sistema lo indica sin asumir conclusiones arbitrarias. El dictado depende del dispositivo de entrada y de la disponibilidad del servicio de reconocimiento de voz.

## Repositorio y antecedentes

La evolución del proyecto se conserva en [Sistemas_expertos_P2](https://github.com/saulotejedaxd/Sistemas_expertos_P2), con las versiones anteriores y la carpeta [`3er-parcial`](https://github.com/saulotejedaxd/Sistemas_expertos_P2/tree/main/3er-parcial). También existe una [copia independiente del tercer parcial](https://github.com/saulotejedaxd/Sistemas-expertos-parcial3).
