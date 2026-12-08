"""Saulo: tercera entrega SOBRE Aplicacion y BaseDeConocimiento del P2."""
import tkinter as tk
from tkinter import ttk
from saulo_sistema_experto import Aplicacion, ARCHIVO
from panel_p3 import PanelInferencia

class AplicacionP3(Aplicacion):
    def __init__(self, ruta=ARCHIVO):
        super().__init__(ruta)
        self.title('Saulo · Sistemas Expertos · Parcial 2 + Parcial 3')
        self.tab_p3=ttk.Frame(self.tabs)
        self.tabs.add(self.tab_p3,text='04  Inferencia + Voz (3P)')
        self.p3=PanelInferencia(self.tab_p3,
           obtener_base=lambda:{'reglas':self.base.reglas,'atomos':self.base.atomos},
           agregar_regla=self._dictado_guardar,
           al_actualizar=self._dictado_refrescar)
        self.p3.pack(fill='both',expand=True)
        self.tabs.select(self.tab_p3)

    def _dictado_guardar(self,texto):
        return self.base.agregar_lote(texto)

    def _dictado_refrescar(self):
        self.invalidar()
        self.actualizar()
        self.tabs.select(self.tab_p3)

if __name__=='__main__':
    import argparse
    from pathlib import Path
    p=argparse.ArgumentParser()
    p.add_argument('--demo',action='store_true',help='Usar base de demostración independiente de la base original')
    args=p.parse_args()
    ruta=Path(__file__).with_name('base_demo_saulo.json') if args.demo else ARCHIVO
    AplicacionP3(ruta=ruta).mainloop()
