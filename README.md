# Sistemas Expertos — Segundo y tercer parcial

**Saulo Jaziel Tejeda Valle · Registro 23310404 · CETI**

Esta entrega continúa el motor del segundo parcial. Se conservan las carpetas `version_1/`, `version_2/` y `version_final/` del repositorio [Sistemas_expertos_P2](https://github.com/saulotejedaxd/Sistemas_expertos_P2). El **tercer parcial** está en la carpeta [`3er-parcial/`](3er-parcial/).

## Empezar en Windows

1. Instalar **Python 3.13** para habilitar las funciones de voz.
2. Descargar y **descomprimir el repositorio completo**.
3. Abrir `3er-parcial/` desde el Explorador de archivos, escribir `cmd` en la barra de direcciones y presionar Enter.
4. Instalar dependencias y correr las pruebas:

```bat
py -3.13 -m pip install -r requirements-voz.txt
py -3.13 -c "import pyaudio, speech_recognition, pyttsx3; print('VOZ LISTA')"
py -3.13 -m unittest test_p3 test_conectores test_error_solo_si test_sistema test_voz_p3 -v
```

5. Abrir la base original: `py -3.13 p3_saulo.py`. Para la demo de los encadenamientos y del micrófono sin alterar la base real: `py -3.13 p3_saulo.py --demo`.

**[Instrucciones completas, errores comunes y video](3er-parcial/README.md)** · [Guion para el video](3er-parcial/GUION_VIDEO_2-3_MIN.md)

Las librerías instaladas no garantizan que el micrófono y las bocinas funcionen: esa prueba debe hacerse físicamente antes de grabar. El reconocimiento por voz necesita Internet.

**Repositorio recomendado para la entrega:** https://github.com/saulotejedaxd/Sistemas_expertos_P2/tree/main/3er-parcial
