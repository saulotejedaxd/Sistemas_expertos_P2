"""Pruebas de regresión P3 (no tocan las bases JSON reales)."""
import itertools
import random
import unittest
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from inferencia_p3 import Exp, analizar, normalizar, sat, hacia_adelante, hacia_atras, resolver_meta, evaluar


def kb(*fs):
    reglas=[{'id':f'R{i+1}','formula':f,'texto':'prueba'} for i,f in enumerate(fs)]
    atomos={a:a for a in ('p','q','r','s','t')}
    return reglas, atomos


class TestInferencias(unittest.TestCase):
    def test_parser_conectores(self):
        for t in ('(p ∧ q) → r','¬(p ∨ q)','p ↔ q','¬¬p','(p → q) ↔ (q → p)'):
            self.assertIsInstance(analizar(t), Exp)
    def test_adelante_cadena(self):
        a,at=kb('p','(p → q)','(q → r)')
        r=hacia_adelante(a,at)
        self.assertEqual(r['estado'],'CONSISTENTE')
        self.assertEqual({k:r['hechos'][k] for k in 'pqr'},dict.fromkeys('pqr',True))
        self.assertEqual(r['total_disparos'],2)
        self.assertTrue(any('R2 se dispara' in s for s in r['pasos']))
    def test_conjuncion_antecedente(self):
        a,at=kb('p','q','((p ∧ q) → r)')
        self.assertTrue(hacia_adelante(a,at)['hechos']['r'])
    def test_no_confundir_disyuncion(self):
        a,at=kb('(p ∨ q)')
        r=hacia_adelante(a,at)
        self.assertNotIn('p',r['hechos']);self.assertNotIn('q',r['hechos'])
    def test_resolucion_disyuncion_por_sat(self):
        a,at=kb('(p ∨ q)','¬p')
        r=hacia_adelante(a,at)
        self.assertTrue(r['hechos']['q']);self.assertFalse(r['hechos']['p'])
    def test_equivalencia_adelante(self):
        a,at=kb('p','(p ↔ q)')
        self.assertTrue(hacia_adelante(a,at)['hechos']['q'])
    def test_adelante_negacion(self):
        a,at=kb('p','(p → ¬q)')
        self.assertFalse(hacia_adelante(a,at)['hechos']['q'])
    def test_contradiccion(self):
        a,at=kb('p','¬p','(p → q)')
        self.assertEqual(hacia_adelante(a,at)['estado'],'INCONSISTENTE')
        self.assertEqual(hacia_atras(a,at,'q')['estado'],'INCONSISTENTE')
    def test_atras_cadena(self):
        a,at=kb('p','(p → q)','(q → r)')
        r=hacia_atras(a,at,'r')
        self.assertEqual(r['estado'],'DEMOSTRADA')
        self.assertTrue(any('R2' in s for s in r['pasos']))
    def test_atras_negativa(self):
        a,at=kb('p','(p → ¬q)')
        self.assertEqual(hacia_atras(a,at,'no q')['estado'],'DEMOSTRADA')
        self.assertEqual(hacia_atras(a,at,'q')['estado'],'REFUTADA')
    def test_ciclo_sin_hechos(self):
        a,at=kb('(p → q)','(q → p)')
        self.assertEqual(hacia_atras(a,at,'q')['estado'],'INDETERMINADA')
    def test_indeterminacion(self):
        a,at=kb('(p → q)')
        self.assertEqual(hacia_atras(a,at,'q')['estado'],'INDETERMINADA')
    def test_texto_meta(self):
        self.assertEqual(resolver_meta('¿no voy a trabajar?',{'p':'voy a trabajar'}),('p',False))
        self.assertEqual(resolver_meta('¬p',{'p':'voy a trabajar'}),('p',False))
        with self.assertRaises(ValueError): resolver_meta('una idea distinta',{'p':'voy a trabajar'})
    def test_falsedad_no_es_ausencia(self):
        a,at=kb('p')
        self.assertEqual(hacia_atras(a,at,'q')['estado'],'INDETERMINADA')
    def test_arbol_compuesto(self):
        a,at=kb('(p ∨ q)','¬p','(q → r)')
        self.assertEqual(hacia_atras(a,at,'r')['estado'],'DEMOSTRADA')
    def test_bases_originales_compatibles(self):
        root = Path(__file__).resolve().parent
        bases = [root / 'base_conocimiento_saulo.json', root / 'conocimiento_elsy.json']
        disponibles = [ruta for ruta in bases if ruta.is_file()]
        self.assertTrue(disponibles, 'Falta la base de conocimiento de esta entrega.')
        for ruta in disponibles:
            with self.subTest(base=ruta.name):
                d = json.loads(ruta.read_text(encoding='utf-8'))
                resultado = hacia_adelante(d['reglas'], d['atomos'])
                self.assertIn(resultado['estado'], ('CONSISTENTE', 'INCONSISTENTE'))
    def test_sat_dpll_con_fuerza_bruta(self):
        random.seed(947)
        def rand_ast(depth):
            if depth==0 or random.random()<.27: return Exp(random.choice('pqr'))
            if random.random()<.21:return Exp('¬',(rand_ast(depth-1),))
            return Exp(random.choice(('∧','∨','→','↔')),(rand_ast(depth-1),rand_ast(depth-1)))
        for _ in range(180):
            formulas=[rand_ast(2) for _ in range(random.randrange(1,5))]
            brute=any(all(evaluar(f,dict(zip('pqr',values))) for f in formulas)
                      for values in itertools.product((False,True),repeat=3))
            self.assertEqual(sat(formulas),brute,repr(formulas))

if __name__=='__main__':unittest.main(verbosity=2)
