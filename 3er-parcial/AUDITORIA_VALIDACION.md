# Auditoría del tercer parcial — Saulo

Verificación efectuada el 8 de diciembre de 2026.

- Código de la interfaz y la base de conocimiento heredados del segundo parcial.
- Átomos de la base: **29**. Reglas: **32**.
- Encadenamiento hacia adelante y atrás: escenario de demostración, comprobado.
- Programa gráfico: comprobado con servidor de pantalla virtual de prueba.
- Pruebas del tercer parcial: **17/17**. Pruebas de síntesis de voz simulada: **2/2**.
- Regresión del parcial anterior: **19/19**.
- Se eliminó la dependencia cruzada en `test_p3.py`.
- Voz: añadido control de inicialización COM de SAPI5 por hilo en Windows y protección ante lecturas simultáneas.
- Archivos .bat: priorizan Python 3.13 de Windows cuando está disponible.

**Límite:** las pruebas de voz son simuladas. No equivalen a una prueba con micrófono y bocinas reales ni garantizan que las dependencias de audio estén instaladas en el equipo de entrega. El dictado utiliza Internet.

**Cómo validar Windows:** desde `3er-parcial`, ejecuta `py -3.13 -m pip install -r requirements-voz.txt`, luego `py -3.13 -m unittest discover -p "test_*.py" -v` y abre el .bat de demostración.
