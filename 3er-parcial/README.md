# Sistemas Expertos — Tercer Parcial | Saulo Jaziel Tejeda Valle

**Registro:** 23310404 · **CETI** · Python (interfaz Tkinter, razonamiento simbólico sin IA generativa).

Esta entrega **extiende el programa del segundo parcial**. Conserva el analizador de oraciones en español, la base `base_conocimiento_saulo.json` (29 átomos y 32 reglas en la versión incluida), los tableaux semánticos y los modelos. El nuevo panel añade encadenamiento hacia adelante, hacia atrás y voz.

**Repositorio recomendado para entregar (mismo repositorio de P2):** https://github.com/saulotejedaxd/Sistemas_expertos_P2/tree/main/3er-parcial

**Copia adicional del tercer parcial:** https://github.com/saulotejedaxd/Sistemas-expertos-parcial3/tree/main/3er-parcial

## 1. Instalar y localizar la carpeta en Windows

1. Instala **Python 3.13 de 64 bits** si aún no lo tienes: https://www.python.org/downloads/ . Puedes conservar otras versiones de Python instaladas.
2. Descarga el repositorio como ZIP desde GitHub (**Code → Download ZIP**) y **extrae todo el ZIP**; no abras el `.bat` desde un ZIP comprimido.
3. En el Explorador de archivos entra a la carpeta **`3er-parcial`**, donde están `p3_saulo.py`, `test_p3.py`, `test_sistema.py` y `requirements-voz.txt`.
4. Escribe **`cmd` en la barra de direcciones** del Explorador y pulsa Enter. Así se abre CMD en la carpeta correcta, sin tener que adivinar rutas de OneDrive.
5. Confirma la ubicación y la versión de Python, ejecutando **un comando por línea**:

```bat
cd
dir p3_saulo.py requirements-voz.txt test_p3.py test_sistema.py
py -3.13 --version
```

Si usas **la carpeta que ya comprobaste** en tu equipo, también puedes entrar mediante:

```bat
cd /d "%USERPROFILE%\SistemasP3_CORREGIDO\Sistemas-expertos-parcial3-main\3er-parcial"
```

No copies esa ruta si extrajiste el programa en otro lugar. Si `dir` indica que no existe un archivo, **todavía estás en la carpeta equivocada**.

## 2. Instalar y comprobar el audio

Desde la **misma carpeta `3er-parcial`**:

```bat
py -3.13 -m pip install -r requirements-voz.txt
py -3.13 -c "import speech_recognition, pyttsx3, pyaudio; print('VOZ LISTA')"
```

La salida **`VOZ LISTA`** confirma que se importaron las librerías. **No confirma** que el micrófono ni las bocinas estén funcionando. El reconocimiento Google de `SpeechRecognition` necesita conexión a Internet; la respuesta hablada usa `pyttsx3`/Windows SAPI5.

Si `pip` dice `No such file or directory: requirements-voz.txt`, vuelve al **paso 1** y corrige la carpeta. Si aparece `ModuleNotFoundError`, repite la instalación con `py -3.13`, no con `py -3` o `pip` de otra versión. Si el micrófono no se detecta, comprueba permisos en **Configuración de Windows → Privacidad → Micrófono** (en Windows 11, **Privacidad y seguridad → Micrófono**) y revisa el dispositivo predeterminado.

Los avisos `Scripts ... not on PATH` durante la instalación **no significan que haya fallado** si termina con `Successfully installed`.

## 3. Ejecutar las pruebas

Ejecuta **cada línea por separado**, desde `3er-parcial`:

```bat
py -3.13 -m unittest test_p3 -v
py -3.13 -m unittest test_conectores test_error_solo_si test_sistema test_voz_p3 -v
```

**Resultados esperados con esta versión:** 17 pruebas del motor P3 + 21 pruebas de los demás módulos = **38 pruebas en total**, terminando en `OK`. Si se ve `FAILED`, lee el detalle; no es un resultado correcto. Las pruebas de audio son simuladas y no sustituyen la comprobación física.

**Si tienes una copia vieja y ves `UnicodeEncodeError` o el fallo `test_largo`:** actualiza `test_sistema.py` desde el repositorio y vuelve a ejecutar las pruebas. La versión corregida lee y escribe UTF-8 explícitamente:

```bat
curl.exe -fL "https://raw.githubusercontent.com/saulotejedaxd/Sistemas_expertos_P2/main/3er-parcial/test_sistema.py" -o test_sistema.py
```

También puedes **descargar de nuevo el repositorio entero** para evitar mezclar archivos viejos con archivos nuevos.

## 4. Abrir el programa

**Modo normal (conserva la base de Saulo):**

```bat
py -3.13 p3_saulo.py
```

O doble clic en `Iniciar_Saulo.bat`.

**Modo demostración (usa `base_demo_saulo.json` independiente):**

```bat
py -3.13 p3_saulo.py --demo
```

O doble clic en `Demo_Saulo.bat`. Este modo es el recomendado para grabar el video sin modificar los 29 átomos y 32 reglas de la base principal.

## 5. Demostrar el funcionamiento (2–3 minutos)

En la pestaña **`04 Inferencia + Voz (3P)`** y con el **modo demo** abierto:

1. **Adelante:** pulsa **`Encadenamiento hacia ADELANTE`**. Se muestran hechos y disparos de `R3`, `R4` y `R5` hasta obtener `Juan puede graduarse`.
2. **Atrás:** en **Meta** escribe exactamente **`Juan puede graduarse`** y pulsa **`Encadenamiento hacia ATRÁS`**. Aparecen las submetas y la justificación.
3. **Voz:** pulsa **`Dictar META`** y di **«Juan puede graduarse»**. El sistema debe transcribir la meta, analizarla y **leer una respuesta**. Usa **`Leer respuesta`** para repetirla si es necesario.
4. **Dictar hechos/reglas:** `Dictar HECHO` o `Dictar REGLA` escucha una oración y muestra una confirmación antes de guardarla. El dictado no importa archivos MP3/WAV directamente.
5. Graba pantalla y audio del equipo/micrófono. Debe escucharse tanto la pregunta como la respuesta. Consulta `GUION_VIDEO_2-3_MIN.md`.

La meta debe coincidir con el **texto de un átomo registrado** o su identificador (por ejemplo `p`). Para otras preguntas, crea antes hechos y reglas que contengan los átomos correspondientes.

## 6. Qué conserva del segundo parcial y alcance de la lógica

- `saulo_sistema_experto.py`: interfaz oscura, analizador en español, árboles semánticos y modelos.
- `base_conocimiento_saulo.json`: base original. **No la sustituyas por la de Elsy.**
- `inferencia_p3.py`: inferencia y comprobación SAT para fórmulas que no admiten disparo Horn directo.
- `panel_p3.py`: pestaña gráfica de encadenamientos, micrófono y explicación.
- `voz_p3.py`: voz a texto (`SpeechRecognition`/PyAudio) y texto a voz (`pyttsx3`).
- `test_p3.py`, `test_sistema.py` y `test_voz_p3.py`: pruebas automatizadas.

La ausencia de una prueba no implica falsedad: la meta puede quedar **INDETERMINADA**. Una base inconsistente se señala como **INCONSISTENTE**, sin extraer conclusiones arbitrarias. El reconocimiento del español se limita a la gramática del programa y no interpreta cualquier frase ambigua.

## 7. Entrega en GitHub

La carpeta `3er-parcial/` ya se encuentra en el **mismo repositorio de segundo parcial**, sin eliminar `version_1/`, `version_2/` o `version_final/`. Entregar esta URL pública:

https://github.com/saulotejedaxd/Sistemas_expertos_P2/tree/main/3er-parcial

Adjunta el video de 2–3 minutos y sigue el procedimiento de **Entregar** del aula. Las actividades externas de la insignia no forman parte de este programa.
