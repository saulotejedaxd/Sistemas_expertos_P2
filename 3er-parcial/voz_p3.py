"""Entrada/salida por voz opcional, separada del motor lógico.
SpeechRecognition: servicio Google para reconocer español (requiere Internet).
pyttsx3: síntesis de voz local sin Internet.
"""

def escuchar_espanol():
    try:
        import speech_recognition as sr
    except ImportError as ex:
        raise RuntimeError('Instala las dependencias de voz con: py -m pip install -r requirements-voz.txt') from ex
    rec = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            rec.adjust_for_ambient_noise(source, duration=0.6)
            audio = rec.listen(source, timeout=8, phrase_time_limit=14)
        texto = rec.recognize_google(audio, language='es-MX')
    except sr.WaitTimeoutError as e:
        raise RuntimeError('No se detectó voz durante 8 segundos.') from e
    except sr.UnknownValueError as e:
        raise RuntimeError('No se entendió el audio. Intenta hablar más claro.') from e
    except sr.RequestError as e:
        raise RuntimeError('No se pudo consultar el reconocimiento de voz. Verifica Internet.') from e
    except (OSError, AttributeError) as e:
        raise RuntimeError(f'No se encontró un micrófono accesible: {e}') from e
    return texto.strip()


def hablar(texto):
    """Sintetiza el texto; en Windows inicializa COM en el hilo que habla.

    La interfaz llama esta función desde un thread secundario: SAPI5 requiere
    que cada hilo inicialice la biblioteca COM antes de crear sus objetos.
    """
    try:
        import pyttsx3
    except ImportError as e:
        raise RuntimeError('Falta pyttsx3. Ejecuta: py -3.13 -m pip install -r requirements-voz.txt') from e

    import os
    com = None
    if os.name == 'nt':
        import ctypes
        com = ctypes.windll.ole32
        resultado = com.CoInitialize(None)
        if resultado not in (0, 1):
            raise RuntimeError(f'No se pudo inicializar audio COM en Windows: HRESULT {resultado}')
    motor = None
    try:
        motor = pyttsx3.init()
        motor.setProperty('rate', 165)
        for voz in motor.getProperty('voices'):
            datos = (str(voz.name) + ' ' + str(voz.id) + ' ' + str(getattr(voz, 'languages', ''))).lower()
            if any(pal in datos for pal in ('spanish', 'español', 'es-mx', 'es_es')):
                motor.setProperty('voice', voz.id)
                break
        motor.say(texto[:1500])
        motor.runAndWait()
    finally:
        try:
            if motor is not None:
                motor.stop()
        finally:
            if com is not None:
                com.CoUninitialize()
