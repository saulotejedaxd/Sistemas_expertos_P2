"""Panel de control P3 que se monta SOBRE cualquiera de las interfaces P2."""
import threading
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
from pathlib import Path
from inferencia_p3 import hacia_adelante, hacia_atras, informe
from voz_p3 import escuchar_espanol, hablar


class PanelInferencia(ttk.Frame):
    def __init__(self, parent, obtener_base, agregar_regla, obtener_meta=None, al_actualizar=None):
        super().__init__(parent, padding=14)
        self.obtener_base=obtener_base
        self.agregar_regla=agregar_regla
        self.al_actualizar=al_actualizar or (lambda:None)
        self.escuchando=False
        self.hablando=False
        self.meta=tk.StringVar(value='')
        self.ultimo=''
        self.respuesta_audio=''
        ttk.Label(self,text='TERCER PARCIAL · ENCADENAMIENTO Y VOZ',font=('Segoe UI',14,'bold')).pack(anchor='w',pady=(0,8))
        ttk.Label(self,text='Trabaja sobre las reglas y hechos guardados del segundo parcial. No modifica tu árbol semántico.').pack(anchor='w')
        barra=ttk.Frame(self);barra.pack(fill='x',pady=(14,7))
        ttk.Button(barra,text='▶ Encadenamiento hacia ADELANTE',command=self.adelante).pack(side='left',padx=(0,7))
        ttk.Label(barra,text='Meta:').pack(side='left')
        ttk.Entry(barra,textvariable=self.meta,width=34).pack(side='left',padx=5)
        ttk.Button(barra,text='◀ Encadenamiento hacia ATRÁS',command=self.atras).pack(side='left')
        ttk.Label(self,text='La meta debe coincidir con una letra o frase registrada (ej.: p, ¬p, voy a trabajar).').pack(anchor='w',pady=(0,8))
        barra2=ttk.Frame(self);barra2.pack(fill='x')
        self.boto=[]
        for label,tipo in [('🎙 Dictar REGLA','regla'),('🎙 Dictar HECHO','hecho'),('🎙 Dictar META','meta')]:
            b=ttk.Button(barra2,text=label,command=lambda modo=tipo:self.dictar(modo))
            b.pack(side='left',padx=(0,7));self.boto.append(b)
        ttk.Button(barra2,text='🔊 Leer respuesta',command=self.leer).pack(side='left',padx=7)
        ttk.Button(barra2,text='Guardar explicación .txt',command=self.exportar).pack(side='left',padx=7)
        self.estado=tk.StringVar(value='Preparado. La voz es opcional; la inferencia funciona sin Internet.')
        ttk.Label(self,textvariable=self.estado,wraplength=930).pack(anchor='w',pady=(10,6))
        self.texto=scrolledtext.ScrolledText(self,wrap='word',font=('Consolas',10),height=24)
        self.texto.pack(fill='both',expand=True)
        self.texto.insert('1.0', '1) Guarda hechos y reglas en la sección de base.\n'
                                '2) Pulsa encadenamiento hacia adelante para ver todos los disparos.\n'
                                '3) Escribe una meta y pulsa encadenamiento hacia atrás.\n'
                                '4) Los botones del micrófono reconocen audio y preguntan antes de guardar.')
        ttk.Label(self,text='Nota: un hecho falso no se deduce por no poder demostrarlo (mundo abierto). '
                  'Si la base es inconsistente, se informa explícitamente.').pack(anchor='w',pady=5)

    def mostrar(self,r,modo):
        self.ultimo=informe(r)
        self.texto.delete('1.0','end');self.texto.insert('1.0',self.ultimo)
        self.estado.set(modo+': '+r['estado'])
        if modo=='Adelante':
            self.respuesta_audio=f'Encadenamiento hacia adelante. Estado {r["estado"]}. '
            self.respuesta_audio+=f'Se dispararon {r.get("total_disparos",0)} reglas. '
            self.respuesta_audio+=f'Se conocen {len(r.get("hechos",{}))} valores de verdad.'
        else:
            self.respuesta_audio=f'La meta {r["meta"]} está {r["estado"].lower()}. '
            self.respuesta_audio+=r['pasos'][-1][:220]
        return r

    def adelante(self):
        try:
            datos=self.obtener_base();r=hacia_adelante(datos['reglas'],datos['atomos'])
            return self.mostrar(r,'Adelante')
        except Exception as e: messagebox.showerror('Inferencia hacia adelante',str(e))

    def atras(self):
        try:
            datos=self.obtener_base();r=hacia_atras(datos['reglas'],datos['atomos'],self.meta.get())
            return self.mostrar(r,'Atrás')
        except Exception as e: messagebox.showerror('Meta inválida',str(e))

    def dictar(self,modo):
        if self.escuchando:return
        self.escuchando=True
        for b in self.boto:b.state(['disabled'])
        self.estado.set('Micrófono activo: habla en español. Límite: 14 segundos.')
        def worker():
            try:r=('ok',escuchar_espanol())
            except Exception as e:r=('error',str(e))
            try:self.after(0,lambda:self.fin_voz(modo,*r))
            except RuntimeError:pass
        threading.Thread(target=worker,daemon=True).start()

    def fin_voz(self,modo,estado,contenido):
        self.escuchando=False
        for b in self.boto:b.state(['!disabled'])
        if estado=='error':
            self.estado.set('Error de voz: '+contenido);messagebox.showwarning('Reconocimiento de voz',contenido);return
        if modo=='meta':
            self.meta.set(contenido);self.estado.set('Meta reconocida: '+contenido)
            if self.atras() is not None:
                self.leer()  # Una consulta hablada recibe automáticamente respuesta audible.
            return
        if messagebox.askyesno('Confirmar dictado',f'El micrófono reconoció:\n\n{contenido}\n\n¿Guardar como {modo} en la base?'):
            try:
                self.agregar_regla(contenido);self.al_actualizar()
                self.estado.set('Dictado guardado en la base: '+contenido)
                self.respuesta_audio='Regla o hecho guardado correctamente.'
                self.texto.delete('1.0','end');self.texto.insert('1.0',contenido+'\n\nGuardado correctamente.')
                self.leer()  # Confirmación audible tras guardar un dictado.
            except Exception as e:messagebox.showerror('No se pudo guardar el dictado',str(e))
        else:self.estado.set('Dictado descartado (no se guardó).')

    def leer(self):
        if self.hablando:
            self.estado.set('Ya se está reproduciendo una respuesta.')
            return
        if not self.respuesta_audio:
            messagebox.showinfo('Sin respuesta','Ejecuta primero un encadenamiento.')
            return
        self.hablando=True
        self.estado.set('Reproduciendo respuesta en voz...')
        texto=self.respuesta_audio

        def terminar(estado, mensaje):
            self.hablando=False
            self.estado.set(mensaje)
            if estado=='error':
                messagebox.showwarning('Audio', mensaje)

        def worker():
            try:
                hablar(texto)
                r=('ok','Lectura terminada.')
            except Exception as e:
                r=('error','Error al reproducir audio: '+str(e))
            try:
                self.after(0,lambda:terminar(*r))
            except RuntimeError:
                pass
        threading.Thread(target=worker,daemon=True).start()

    def exportar(self):
        if not self.ultimo:return messagebox.showinfo('Sin explicación','Ejecuta primero el encadenamiento.')
        p=filedialog.asksaveasfilename(defaultextension='.txt',filetypes=[('Archivo de texto','*.txt')])
        if p:
            try:Path(p).write_text(self.ultimo,encoding='utf-8');self.estado.set('Explicación exportada.')
            except OSError as e:messagebox.showerror('Error',str(e))
