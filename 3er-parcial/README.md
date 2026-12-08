# Sistemas expertos · 3er parcial — Saulo Jaziel Tejeda Valle (23310404)

**Continuación del motor del segundo parcial en el mismo repositorio**, en la carpeta `3er-parcial/`, conservando el código anterior en [`version_final/`](../version_final/): se mantienen `saulo_sistema_experto.py`, el analizador de conectivos, los **tableaux semánticos**, los átomos y la base JSON. Se agregan `p3_saulo.py`, `inferencia_p3.py`, `panel_p3.py` y `voz_p3.py`.

## Instalación y ejecución (Windows)

1. Instalar Python **3.10 o posterior** de https://www.python.org/downloads/ y habilitar Python en PATH.
2. Descomprimir el ZIP completo (no abrir `.bat` dentro del ZIP).
3. Ejecutar `Iniciar_Saulo.bat`, o `py -3 p3_saulo.py` en CMD desde esta carpeta.
4. Para habilitar la **voz**, ejecutar `py -m pip install -r requirements-voz.txt`. Es opcional: los encadenamientos y el árbol funcionan sin los módulos de audio.
5. Si Windows no detecta el micrófono, revisar los permisos en Configuración > Privacidad y seguridad > Micrófono. Para reconocimiento de audio se requiere **Internet**.

**Importante en Windows con Python 3.15:** PyAudio 0.2.14 no proporciona ruedas precompiladas para esa versión de Python. Si `pip install -r requirements-voz.txt` falla compilando PyAudio, instala Python 3.13 de https://www.python.org/downloads/ y usa estos comandos desde la carpeta `3er-parcial`:

```bat
py -3.13 -m pip install -r requirements-voz.txt
py -3.13 -c "import speech_recognition, pyttsx3, pyaudio; print('Voz lista')"
py -3.13 p3_saulo.py --demo
```

Si la instalación falla, revisa las líneas finales del error de `pip`; las pruebas lógicas no necesitan el micrófono y pueden ejecutarse independientemente.


## Demostración rápida SIN modificar la base del parcial 2

Ejecuta `Demo_Saulo.bat` y utiliza la meta `Juan puede graduarse`. La base de prueba se guarda en `base_demo_saulo.json`, independiente de la base original. Se recomienda esta opción para grabar el video y mostrar las cadenas R3, R4 y R5.

## Cómo usar el motor del 2.º y del 3.er parcial

En las pestañas **01 Base**, **02 Árbol** y **03 Modelos** permanecen las herramientas del segundo parcial. Para agregar reglas, abrir «01 Base», escribir **una oración por línea** y pulsar «Analizar y guardar». No se deben confundir **hechos** con **condicionales**: «Juan estudia» establece un hecho; «Si Juan estudia, entonces Juan aprueba el examen» solo registra la implicación, y no demuestra por sí sola que estudie ni que apruebe.

La pestaña **04 Inferencia + Voz (3P)** introduce los requisitos nuevos:

- **Encadenamiento hacia adelante:** pulsa «Encadenamiento hacia ADELANTE». Muestra los hechos disponibles, las reglas que se disparan **en orden** y cada conclusión. Se detiene cuando llega al punto fijo. Para expresiones no Horn, el motor usa además una prueba SAT exacta para deducir literales válidos, diferenciándola explícitamente de los disparos.
- **Encadenamiento hacia atrás:** escribe una **meta** usando un identificador (`p`, `¬q`) o el **texto literal** de un átomo («Juan aprueba el examen», «no Juan estudia»), y pulsa «Encadenamiento hacia ATRÁS». Se presentan submetas, reglas y premisas. Si una conclusión solo puede establecerse usando fórmulas generales, se etiqueta como **SAT**, no se inventa una cadena de reglas.
- **Voz:** «Dictar REGLA»/«Dictar HECHO» activa el micrófono, pasa el audio a texto y solicita **confirmación antes de guardar**. «Dictar META» transcribe, consulta y **responde automáticamente por voz**. Tras confirmar un hecho o una regla dictados, también confirma el guardado por voz. «Leer respuesta» permite repetirla. El micrófono usa `SpeechRecognition` + `PyAudio` y el servicio Google de transcripción `es-MX`; requiere Internet y puede estar sujeto a límites del proveedor. `pyttsx3` sintetiza la respuesta sin conexión.
- **Guardar explicación:** exporta a TXT los disparos, submetas y conclusiones para documentar el video.

## Ejemplo reproducible (usar en base vacía temporal para no mezclar con tu práctica)

Copia las líneas de `EJEMPLO_DEMOSTRACION_P3.txt` en una base de prueba:

```text
Juan estudia
Juan entrega la tarea
Si Juan estudia y Juan entrega la tarea, entonces Juan aprueba el examen
Si Juan aprueba el examen, entonces Juan recibe su certificado
Si Juan recibe su certificado, entonces Juan puede graduarse
```

**Adelante:** las reglas condicionales se disparan en cadena y concluyen que Juan puede graduarse.
**Atrás:** meta «Juan puede graduarse»; muestra primero la meta, después que necesita certificado, después examen, y finalmente los hechos estudiar y entregar tarea.
**Voz:** dicta «Juan estudia» como hecho a una base de demostración; confirma la transcripción y usa «Leer respuesta».

## Alcance y exactitud lógica

- Base inconsistente → `INCONSISTENTE`, sin presentar conclusiones por explosión lógica.
- No poder demostrar `p` **no** implica demostrar `¬p` (mundo abierto). Estado `INDETERMINADA` si ambos son posibles.
- Fórmulas `∨`, `↔`, negaciones compuestas y otras expresiones pueden necesitar la **verificación semántica SAT**; no se consideran reglas Horn disparables cuando su consecuente no es una conjunción de literales.
- «No Juan estudia» y `¬p` son negación **explícita**; el reconocimiento exacto del español sigue limitado a la gramática documentada del segundo parcial. Los sinónimos no se asumen equivalentes automáticamente.
- El SAT utiliza DPLL con CNF de Tseitin, sin IA ni servicios externos. La transcripción de voz sí usa un servicio externo de voz a texto.
- Para una base extensa, el SAT puede tardar más que el encadenamiento Horn. Ejecuta primero las pruebas con un ejemplo pequeño.

## Pruebas

```bat
py -3 -m unittest test_p3 -v
py -3 -m unittest test_conectores test_error_solo_si test_sistema -v
```

## Preparación del repositorio/commit

Esta carpeta `3er-parcial/` ya está publicada dentro del **mismo repositorio público del segundo parcial**, y `version_final/` permanece intacta. El commit del tercer parcial incorpora los dos encadenamientos, la voz, las instrucciones y las pruebas.

## Entrega

Grabar un video propio de **2 a 3 minutos** con pruebas reales del micrófono; ver `GUION_VIDEO_2-3_MIN.md`. Publicar el repositorio y entregar la URL de la carpeta `3er-parcial/`. El curso y la insignia son parte separada de la actividad; estos archivos se concentran solo en el programa.
