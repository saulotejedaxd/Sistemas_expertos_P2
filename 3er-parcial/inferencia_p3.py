"""Motor P3: encadenamientos explicables + comprobación SAT exacta.

Extensión INDEPENDIENTE de la GUI del parcial 2. No modifica su gramática,
base JSON ni árbol semántico. Python estándar, sin IA.
"""
from __future__ import annotations
from dataclasses import dataclass
import re
import unicodedata

@dataclass(frozen=True)
class Exp:
    op: str
    hijos: tuple['Exp', ...] = ()


def lit(n: Exp):
    """(nombre, verdad) para literales, None para fórmulas complejas."""
    if not n.hijos:
        return n.op, True
    if n.op == '¬' and not n.hijos[0].hijos:
        return n.hijos[0].op, False
    return None


def neg(n): return Exp('¬', (n,))


def simbolo(n):
    if not n.hijos: return n.op
    if n.op == '¬': return '¬'+simbolo(n.hijos[0])
    return f'({simbolo(n.hijos[0])} {n.op} {simbolo(n.hijos[1])})'


class Parser:
    """Lee las fórmulas SIMBÓLICAS almacenadas por ambos parciales 2."""
    def __init__(self, s):
        self.tokens = []
        i = 0
        while i < len(s):
            if s[i].isspace(): i += 1; continue
            m = re.match(r'[A-Za-z][A-Za-z0-9_]*|[()¬∧∨→↔]', s[i:])
            if not m: raise ValueError(f'Fórmula: símbolo desconocido en {s[i:i+18]!r}')
            self.tokens.append(m.group()); i += len(m.group())
        self.i = 0
    def peek(self): return self.tokens[self.i] if self.i < len(self.tokens) else None
    def eat(self, a=None):
        x = self.peek()
        if x is None or a is not None and x != a:
            raise ValueError(f'Fórmula incompleta: esperaba {a!r}, apareció {x!r}')
        self.i += 1; return x
    def parse(self):
        n = self.equiv()
        if self.peek() is not None: raise ValueError(f'Símbolo extra: {self.peek()}')
        return n
    def equiv(self):
        n = self.impl()
        while self.peek() == '↔':
            self.eat(); n = Exp('↔', (n, self.impl()))
        return n
    def impl(self):
        n = self.oro()
        if self.peek() == '→':
            self.eat(); return Exp('→', (n, self.impl()))
        return n
    def oro(self):
        n = self.andy()
        while self.peek() == '∨':
            self.eat(); n = Exp('∨', (n, self.andy()))
        return n
    def andy(self):
        n = self.unary()
        while self.peek() == '∧':
            self.eat(); n = Exp('∧', (n, self.unary()))
        return n
    def unary(self):
        t = self.eat()
        if t == '¬': return neg(self.unary())
        if t == '(':
            n = self.equiv(); self.eat(')'); return n
        if t in {'∧','∨','→','↔',')'}: raise ValueError('Se esperaba un átomo')
        return Exp(t)


def analizar(s): return Parser(s).parse()


def separar_and(n):
    return separar_and(n.hijos[0]) + separar_and(n.hijos[1]) if n.op == '∧' and n.hijos else [n]


def normalizar(n):
    """Elimina implicaciones y bicondicionales sin perder equivalencia."""
    if not n.hijos: return n
    if n.op == '¬': return Exp('¬', (normalizar(n.hijos[0]),))
    a, b = (normalizar(h) for h in n.hijos)
    if n.op == '→': return Exp('∨', (neg(a), b))
    if n.op == '↔':
        return Exp('∧', (Exp('∨', (neg(a), b)), Exp('∨', (neg(b), a))))
    return Exp(n.op, (a,b))


def tseitin(formulas):
    """CNF de Tseitin, satisfacibilidad equivalente y en tiempo lineal."""
    ids, clauses = {}, []
    def new(): return len(ids)+1
    def atom(k):
        if k not in ids: ids[k] = new()
        return ids[k]
    memo = {}
    def encode(n):
        if n in memo: return memo[n]
        if not n.hijos:
            v = atom(('atomo',n.op)); memo[n]=v; return v
        h = [encode(x) for x in n.hijos]
        v = atom(('aux',n)); memo[n]=v
        if n.op == '¬':
            a=h[0]; clauses.extend([(-v,-a),(v,a)])
        elif n.op == '∧':
            a,b=h; clauses.extend([(-v,a),(-v,b),(v,-a,-b)])
        elif n.op == '∨':
            a,b=h; clauses.extend([(v,-a),(v,-b),(-v,a,b)])
        else: raise ValueError('Operador no convertido: '+n.op)
        return v
    for f in formulas: clauses.append((encode(normalizar(f)),))
    return clauses


def sat(formulas):
    """DPLL exacto: devuelve True si existe un modelo, False si no."""
    clauses = tseitin(formulas)
    def dpll(cs, assignment):
        while True:
            simplified=[]; units=[]
            for clause in cs:
                if any((x > 0) == assignment[abs(x)] for x in clause if abs(x) in assignment):
                    continue
                rem=[x for x in clause if abs(x) not in assignment]
                if not rem: return False
                if len(rem)==1: units.append(rem[0])
                simplified.append(rem)
            cs=simplified
            if not cs: return True
            if not units: break
            for u in units:
                k=abs(u); v=u>0
                if k in assignment and assignment[k]!=v: return False
                assignment[k]=v
        counts={}
        for clause in cs:
            for x in clause: counts[abs(x)]=counts.get(abs(x),0)+1
        var=max(counts,key=counts.get)
        for value in (True,False):
            a=assignment.copy(); a[var]=value
            if dpll(cs,a): return True
        return False
    return dpll(clauses,{})


def evaluar(n, valores):
    """Tres valores: True/False/None (desconocido), sin mundo cerrado."""
    l=lit(n)
    if l is not None:
        a,v=l
        return valores[a]==v if a in valores else None
    if n.op=='¬':
        r=evaluar(n.hijos[0],valores)
        return None if r is None else not r
    a,b=(evaluar(h,valores) for h in n.hijos)
    if n.op=='∧': return False if a is False or b is False else True if a is True and b is True else None
    if n.op=='∨': return True if a is True or b is True else False if a is False and b is False else None
    if n.op=='→': return evaluar(normalizar(n),valores)
    if n.op=='↔': return evaluar(normalizar(n),valores)
    raise ValueError(n.op)


def compilar(reglas):
    fs=[]; producciones=[]; hechos=[]; limitaciones=[]
    for r in reglas:
        root=analizar(r['formula']); fs.append(root)
        for parte in separar_and(root):
            l=lit(parte)
            if l is not None:
                hechos.append((l,r['id']))
            elif parte.op in ('→','↔'):
                opciones=[(parte.hijos[0],parte.hijos[1])]
                if parte.op=='↔': opciones.append((parte.hijos[1],parte.hijos[0]))
                for ix,(premisa,resultado) in enumerate(opciones):
                    consequentes=separar_and(resultado)
                    if all(lit(c) is not None for c in consequentes):
                        producciones.append({'id':r['id']+(' (inversa)' if ix else ''),
                                            'condicion':premisa,'resultados':[lit(c) for c in consequentes]})
                    else:
                        limitaciones.append(f"{r['id']}: su consecuencia es compuesta no conjuntiva; se evalúa por SAT.")
            else: limitaciones.append(f"{r['id']}: fórmula general; se evalúa por SAT, no como regla de disparo.")
    return fs,producciones,hechos,limitaciones


def letra_valor(l): return ('¬' if not l[1] else '')+l[0]


def hacia_adelante(reglas, atomos):
    fs, prods, iniciales, limits=compilar(reglas)
    if not sat(fs):
        return {'estado':'INCONSISTENTE','pasos':['La base no tiene modelo: las reglas no pueden ser todas verdaderas.'],
                'hechos':{},'observaciones':limits,'total_disparos':0}
    valores={};pasos=[];disparados=set();num_disparos=0
    for literal,rid in iniciales:
        a,v=literal
        if a not in valores:
            valores[a]=v;pasos.append(f'{rid} es un hecho: {a} = {"V" if v else "F"}.')
    for _ in range(len(atomos)*2+len(prods)+3):
        cambio=False
        for ix,p in enumerate(prods):
            if ix in disparados: continue
            if evaluar(p['condicion'],valores) is not True:continue
            disparados.add(ix);num_disparos+=1
            evidencia=f"{simbolo(p['condicion'])} es V"
            nuevos=[]
            for a,v in p['resultados']:
                if a not in valores:
                    valores[a]=v;nuevos.append(f'{a} = {"V" if v else "F"}');cambio=True
            pasos.append(f"{p['id']} se dispara porque {evidencia} → " + (', '.join(nuevos) if nuevos else 'consecuencia ya conocida') + '.')
        # Se obtienen también conclusiones atómicas que el encadenamiento
        # sintáctico no detecta (por ej. p∨q, ¬p ⊨ q).
        for a in atomos:
            if a in valores:continue
            p=Exp(a)
            if not sat(fs+[neg(p)]):
                valores[a]=True;cambio=True;pasos.append(f'Deducción semántica SAT: {a} = V (la negación es insatisfacible).')
            elif not sat(fs+[p]):
                valores[a]=False;cambio=True;pasos.append(f'Deducción semántica SAT: {a} = F (la afirmación es insatisfacible).')
        if not cambio:break
    pasos.append('Cierre: no hay más consecuencias atómicas demostrables con esta base.')
    return {'estado':'CONSISTENTE','pasos':pasos,'hechos':valores,
            'observaciones':limits,'total_disparos':num_disparos}


def limpiar_meta(s):
    s=unicodedata.normalize('NFC',s.strip().strip('¿?!. '))
    s=re.sub(r'^\s*(?:demuestra\s+que|es\s+verdad\s+que|pregunta\s*:)\s*','',s,flags=re.I)
    return ' '.join(s.split())


def resolver_meta(meta, atomos):
    """Metas positivas o negativas por letra o texto literal registrado."""
    q=limpiar_meta(meta); negada=False
    if q.startswith('¬'):negada=True;q=q[1:].strip()
    elif q.casefold().startswith('no '):negada=True;q=q[3:].strip()
    else:
        m=re.search(r'\s+no\s+',q,flags=re.I)
        if m: negada=True; q=(q[:m.start()]+' '+q[m.end():]).strip()
    lookup={re.sub(r'\s+',' ',s.casefold().strip()):a for a,s in atomos.items()}
    if q in atomos:a=q
    else:a=lookup.get(q.casefold())
    if a is None:raise ValueError('La meta no coincide con ningún átomo registrado. Usa una letra o el texto exacto de la tabla de átomos.')
    return (a,not negada)


def hacia_atras(reglas, atomos, meta):
    goal=resolver_meta(meta,atomos)
    fs,prods,hechos,limits=compilar(reglas)
    if not sat(fs):
        return {'estado':'INCONSISTENTE','meta':letra_valor(goal),
                'pasos':['Base contradictoria: no se afirma ninguna conclusión por explosión lógica.'],
                'observaciones':limits}
    hechos_por_lit={}
    for l,r in hechos:hechos_por_lit.setdefault(l,r)
    def demostrar(g,visitados,indent=0):
        pref='  '*indent
        if g in hechos_por_lit:
            return [f'{pref}✓ {letra_valor(g)} es hecho explícito ({hechos_por_lit[g]}).']
        if g in visitados:return None
        for p in prods:
            if g not in p['resultados']:continue
            def premisa(n,path,depth):
                l=lit(n)
                if l:return demostrar(l,path,depth)
                if n.op=='∧':
                    l1=premisa(n.hijos[0],path,depth)
                    l2=premisa(n.hijos[1],path,depth) if l1 else None
                    return l1+l2 if l1 and l2 else None
                if n.op=='∨':
                    return premisa(n.hijos[0],path,depth) or premisa(n.hijos[1],path,depth)
                # Fallback seguro: la condición compleja está demostrada
                # semánticamente; no se finge una derivación por reglas.
                if not sat(fs+[neg(n)]):
                    return [f'{"  "*depth}✓ {simbolo(n)} se deduce por comprobación SAT.']
                return None
            chain=premisa(p['condicion'],visitados|{g},indent+1)
            if chain:
                return [f'{pref}Busco {letra_valor(g)}. Pruebo {p["id"]}: {simbolo(p["condicion"])} → {letra_valor(g)}.']+chain+[f'{pref}✓ Se demuestra {letra_valor(g)} por {p["id"]}.']
        # Puede existir un subobjetivo que se sigue de fórmulas generales
        # sin ninguna producción disparable (p∨q y ¬p demuestran q).
        sub=Exp(g[0]) if g[1] else neg(Exp(g[0]))
        if not sat(fs+[neg(sub)]):
            return [f'{pref}✓ {letra_valor(g)} se deduce semánticamente por SAT (sin regla individual de disparo).']
        return None
    prueba=demostrar(goal,set())
    n=Exp(goal[0]) if goal[1] else neg(Exp(goal[0]))
    if prueba:
        return {'estado':'DEMOSTRADA','meta':letra_valor(goal),'pasos':prueba,'observaciones':limits}
    if not sat(fs+[neg(n)]):
        return {'estado':'DEMOSTRADA (SAT)','meta':letra_valor(goal),
                'pasos':['La base implica la meta: base ∧ ¬meta es insatisfacible.',
                         'No existe una cadena de reglas disparables que la justifique directamente; demostración semántica exacta.'],
                'observaciones':limits}
    if not sat(fs+[n]):
        return {'estado':'REFUTADA','meta':letra_valor(goal),
                'pasos':['La negación de la meta se deduce de la base (base ∧ meta es insatisfacible).'],
                'observaciones':limits}
    return {'estado':'INDETERMINADA','meta':letra_valor(goal),
            'pasos':['No se puede probar ni refutar la meta con las reglas actuales. No se supone que sea falsa.'],
            'observaciones':limits}


def informe(r):
    h='ESTADO: '+r['estado']
    if 'meta' in r: h+='\nMETA: '+r['meta']
    if 'hechos' in r and r['hechos']:
        h+='\nCONCLUSIONES: '+', '.join(f'{a}={"V" if v else "F"}' for a,v in r['hechos'].items())
    if 'total_disparos' in r:h+=f'\nREGLAS DISPARADAS: {r["total_disparos"]}'
    h+='\n\nJUSTIFICACIÓN PASO A PASO\n'+'\n'.join(f'{i}. {s}' for i,s in enumerate(r['pasos'],1))
    if r['observaciones']:h+='\n\nALCANCE\n'+'\n'.join(r['observaciones'])
    return h
