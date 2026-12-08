"""Verificaciones del contrato de síntesis de voz sin equipo de audio."""
import sys
import types
import unittest
from unittest.mock import patch
from voz_p3 import hablar

class VozFalsa:
    def __init__(self):
        self.frases=[]
        self.propiedades=[]
        self.terminado=False
    def setProperty(self,k,v):self.propiedades.append((k,v))
    def getProperty(self,k):return [types.SimpleNamespace(id='es-MX',name='Spanish Mexican',languages=['es-MX'])]
    def say(self,frase):self.frases.append(frase)
    def runAndWait(self):self.terminado=True
    def stop(self):pass

class PruebasVoz(unittest.TestCase):
    def test_texto_de_respuesta_a_sintetizador(self):
        fake=VozFalsa()
        with patch.dict(sys.modules,{'pyttsx3':types.SimpleNamespace(init=lambda:fake)}):
            hablar('La meta se ha demostrado.')
        self.assertEqual(fake.frases,['La meta se ha demostrado.'])
        self.assertTrue(fake.terminado)
        self.assertIn(('voice','es-MX'),fake.propiedades)

    def test_limite_de_longitud(self):
        fake=VozFalsa()
        with patch.dict(sys.modules,{'pyttsx3':types.SimpleNamespace(init=lambda:fake)}):
            hablar('A'*1600)
        self.assertEqual(len(fake.frases[0]),1500)

if __name__=='__main__':unittest.main()
