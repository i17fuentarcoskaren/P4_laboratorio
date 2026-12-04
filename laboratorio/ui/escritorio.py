
"""Interfaz de escritorio: ventana principal y navegación."""

from collections.abc import Callable
from typing import Any

import customtkinter as ctk

from ..app.controlador import ESTADOS, NIVELES, TIPOS, Controlador

AZUL = "#142D43"
TEAL = "#237E82"
VERDE = "#047857"
ROJO = "#B91C1C"
GRIS = "#64748B"
ELIGE_ESTADO = "Elige el nuevo estado…"

# Color de cada estado de orden (sólo presentación).
COLORES_ESTADO = {
    "ABIERTA": "#2563EB",
    "EN_CURSO": "#D97706",
    "CERRADA": "#047857",
    "CANCELADA": "#B91C1C",
}


class VentanaPrincipal(ctk.CTk):
    """Ventana principal del laboratorio de análisis clínicos."""

    def __init__(self, controlador: Controlador) -> None:
        # Inicializar la ventana heredada de CustomTkinter.
        super().__init__()
        self.controlador = controlador
        self.historial: list[str] = []
        self.pantalla = "Inicio"
        self._sondeo: str | None = None
        # Acción opcional de la pantalla actual cuando llegan eventos del monitor.
        self._al_evento: Callable[[], None] | None = None
        self.title("Laboratorio de análisis clínicos")
        # Ajustar al tamaño de la pantalla: con el escalado de Windows (125-150 %)
        # una ventana fija de 1200x700 puede salirse del monitor.
        escala = max(self.winfo_fpixels("1i") / 96, 1.0)
        ancho = min(1200, int(self.winfo_screenwidth() / escala * 0.9))
        alto = min(700, int(self.winfo_screenheight() / escala * 0.85))
        self.geometry(f"{ancho}x{alto}")
        self.minsize(800, 520)
        self.configure(fg_color="#F1F5F9")

        # La columna principal crece al ampliar la ventana.
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.menu = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color=AZUL)
        self.menu.grid(row=0, column=0, sticky="nsew")
        self.menu.grid_propagate(False)
        self.menu.grid_columnconfigure(0, weight=1)
        self.menu.grid_rowconfigure(9, weight=1)

        ctk.CTkLabel(self.menu, text="LAB CLÍNICO", text_color="white",
                     font=("Arial", 24, "bold")).grid(row=0, column=0, pady=(30, 4))
        ctk.CTkLabel(self.menu, text="Sistema de gestión", text_color="#CBD5E1").grid(
            row=1, column=0, pady=(0, 25))

        # Guardar los botones para destacar la pantalla seleccionada.
        self.botones: dict[str, ctk.CTkButton] = {}
        modulos = ("Inicio", "Estudios", "Pacientes", "Órdenes", "Reportes", "Monitor")
        for fila, modulo in enumerate(modulos, start=2):
            boton = ctk.CTkButton(
                self.menu, text=modulo, anchor="w", height=42,
                fg_color="transparent", hover_color=TEAL,
                command=lambda nombre=modulo: self.mostrar_pantalla(nombre),
            )
            boton.grid(row=fila, column=0, padx=15, pady=4, sticky="ew")
            self.botones[modulo] = boton

        ctk.CTkButton(self.menu, text="Salir", fg_color="#9F3544",
                      hover_color="#802936", command=self.cerrar).grid(
            row=10, column=0, padx=15, pady=20, sticky="ew")

        self.contenido = ctk.CTkFrame(self, fg_color="transparent")
        self.contenido.grid(row=0, column=1, padx=16, pady=15, sticky="nsew")
        self.mostrar_pantalla("Inicio")
        self.protocol("WM_DELETE_WINDOW", self.cerrar)
        self._sondeo = self.after(500, self.sondear)

    # ------------------------------------------------------------ navegación
    def mostrar_pantalla(self, nombre: str) -> None:
        """Cambiar el contenido sin abrir otra ventana."""
        self.pantalla = nombre
        self._al_evento = None
        # Eliminar los componentes de la pantalla anterior.
        for componente in self.contenido.winfo_children():
            componente.destroy()

        for modulo, boton in self.botones.items():
            boton.configure(fg_color=TEAL if modulo == nombre else "transparent")

        ctk.CTkLabel(self.contenido, text=nombre, text_color=AZUL,
                     font=("Arial", 30, "bold")).pack(anchor="w", pady=(0, 15))

        if nombre == "Inicio":
            self.mostrar_inicio()
        elif nombre == "Estudios":
            self.mostrar_estudios()
        elif nombre == "Pacientes":
            self.mostrar_pacientes()
        elif nombre == "Órdenes":
            self.mostrar_ordenes()
        elif nombre == "Reportes":
            self.mostrar_reportes()
        elif nombre == "Monitor":
            self.mostrar_monitor()

    # --------------------------------------------------------------- ayudas
    def _llenar_tabla(self, tabla: ctk.CTkScrollableFrame, titulos: tuple[str, ...],
                      filas: list[tuple[str, ...]], pesos: tuple[int, ...],
                      acciones: tuple[tuple[str, Callable[[tuple[str, ...]], None], str], ...] = (),
                      ) -> None:
        """Dibujar encabezados y filas; sólo presentación, sin reglas de negocio.

        ``acciones`` agrega a cada fila botones (texto, función(fila), color).
        """
        for widget in tabla.winfo_children():
            widget.destroy()
        columnas = len(titulos) + (1 if acciones else 0)
        for i, titulo in enumerate(titulos):
            tabla.grid_columnconfigure(i, weight=pesos[i])
            ctk.CTkLabel(tabla, text=titulo, text_color=AZUL, font=("Arial", 13, "bold")).grid(
                row=0, column=i, padx=5, pady=8, sticky="w")
        if acciones:
            tabla.grid_columnconfigure(len(titulos), weight=0)
        if not filas:
            ctk.CTkLabel(tabla, text="Sin registros.").grid(
                row=1, column=0, columnspan=columnas, padx=5, pady=5, sticky="w")
        for j, fila in enumerate(filas, start=1):
            for i, texto in enumerate(fila):
                estilo: dict[str, Any] = {}
                if texto in COLORES_ESTADO:
                    estilo = {"text_color": COLORES_ESTADO[texto], "font": ("Arial", 13, "bold")}
                ctk.CTkLabel(tabla, text=texto, anchor="w", wraplength=260, **estilo).grid(
                    row=j, column=i, padx=5, pady=5, sticky="ew")
            if acciones:
                caja = ctk.CTkFrame(tabla, fg_color="transparent")
                caja.grid(row=j, column=len(titulos), padx=5, pady=3, sticky="e")
                for etiqueta, accion, color in acciones:
                    ctk.CTkButton(
                        caja, text=etiqueta, width=72, height=26, fg_color=color,
                        command=lambda f=fila, a=accion: a(f),
                    ).pack(side="left", padx=2)

    def _confirmar(self, texto: str, al_confirmar: Callable[[], None]) -> None:
        """Ventana modal de confirmación antes de eliminar."""
        dialogo = ctk.CTkToplevel(self)
        dialogo.title("Confirmar eliminación")
        dialogo.geometry("400x190")
        dialogo.resizable(False, False)
        dialogo.transient(self)
        ctk.CTkLabel(dialogo, text=texto, wraplength=350, font=("Arial", 14)).pack(
            padx=20, pady=(25, 8))
        ctk.CTkLabel(dialogo, text="Esta acción no se puede deshacer.", text_color=ROJO).pack()
        botones = ctk.CTkFrame(dialogo, fg_color="transparent")
        botones.pack(pady=18)

        def aceptar() -> None:
            dialogo.destroy()
            al_confirmar()

        ctk.CTkButton(botones, text="Cancelar", width=120, fg_color=GRIS,
                      command=dialogo.destroy).pack(side="left", padx=8)
        ctk.CTkButton(botones, text="Eliminar", width=120, fg_color=ROJO,
                      command=aceptar).pack(side="left", padx=8)

        def enfocar() -> None:
            # CTkToplevel necesita unos milisegundos antes de poder capturar el foco.
            try:
                dialogo.lift()
                dialogo.focus()
                dialogo.grab_set()
            except Exception:  # el usuario ya cerró el diálogo
                pass

        dialogo.after(150, enfocar)

    @staticmethod
    def _texto_error(error: Exception) -> str:
        """Mensaje legible; KeyError trae sólo la clave entre comillas."""
        if isinstance(error, KeyError):
            return f"No se encontró {error.args[0]}; actualiza la pantalla."
        return str(error)

    @staticmethod
    def _avisar(etiqueta: ctk.CTkLabel, texto: str, correcto: bool) -> None:
        etiqueta.configure(text=texto, text_color=VERDE if correcto else ROJO)
        etiqueta.grid()  # reaparece donde se colocó originalmente

    @staticmethod
    def _opciones(filas: list[dict[str, str]], *campos: str) -> list[str]:
        """Textos 'CLAVE · nombre' para un menú desplegable."""
        valores = [" · ".join(fila[campo] for campo in campos) for fila in filas]
        return valores or ["(sin datos)"]

    @staticmethod
    def _clave_de(menu: ctk.CTkOptionMenu) -> str | None:
        """Extraer la clave del elemento elegido; None si el menú está vacío."""
        texto = menu.get()
        return None if texto.startswith("(") else texto.split(" ")[0]

    # --------------------------------------------------------------- Inicio
    def mostrar_inicio(self) -> None:
        """Consultar datos reales mediante el controlador."""
        estudios = self.controlador.estudios()
        pacientes = self.controlador.pacientes()
        ordenes = self.controlador.ordenes()
        tarjetas = ctk.CTkFrame(self.contenido, fg_color="transparent")
        tarjetas.pack(fill="x", pady=10)
        for i, (nombre, cantidad) in enumerate((
                ("Estudios", len(estudios)), ("Pacientes", len(pacientes)),
                ("Órdenes", len(ordenes)),
        )):
            tarjetas.grid_columnconfigure(i, weight=1)
            tarjeta = ctk.CTkFrame(tarjetas, fg_color="white")
            tarjeta.grid(row=0, column=i, padx=5, sticky="ew")
            ctk.CTkLabel(tarjeta, text=nombre).pack(pady=(15, 0))
            ctk.CTkLabel(tarjeta, text=str(cantidad), text_color=TEAL,
                         font=("Arial", 32, "bold")).pack(pady=(0, 15))
        ctk.CTkLabel(self.contenido, text="Órdenes por estado", text_color=AZUL,
                     font=("Arial", 20, "bold")).pack(anchor="w", pady=10)
        # El reporte se obtiene del servicio; no se recalculan reglas de negocio.
        reporte = self.controlador.reportes()["Conteo por estado"].replace("\n", "   ·   ")
        ctk.CTkLabel(self.contenido, text=reporte, wraplength=650).pack(anchor="w")
        ctk.CTkButton(self.contenido, text="Actualizar",
                      command=lambda: self.mostrar_pantalla("Inicio")).pack(anchor="w", pady=15)
        self.mostrar_eventos()

    # ------------------------------------------------------------- Estudios
    def mostrar_estudios(self) -> None:
        """Catálogo: altas, edición y eliminación mediante el controlador."""
        formulario = ctk.CTkFrame(self.contenido, fg_color="white")
        formulario.pack(fill="x", pady=(0, 15))
        tipo = ctk.CTkOptionMenu(formulario, values=list(TIPOS))
        tipo.set("HEM")
        nombre = ctk.CTkEntry(formulario, placeholder_text="Nombre del estudio")
        precio = ctk.CTkEntry(formulario, placeholder_text="Precio base")
        atributo = ctk.CTkEntry(formulario, placeholder_text="Parámetros")
        for i, (titulo, campo) in enumerate(zip(
                ("Tipo", "Nombre", "Precio base", "Atributo"),
                (tipo, nombre, precio, atributo),
        )):
            formulario.grid_columnconfigure(i, weight=1)
            ctk.CTkLabel(formulario, text=titulo).grid(
                row=0, column=i, padx=8, pady=(10, 0), sticky="w")
            campo.grid(row=1, column=i, padx=8, pady=5, sticky="ew")
        ayuda = ctk.CTkLabel(formulario, text=TIPOS[tipo.get()])
        ayuda.grid(row=2, column=0, columnspan=4, sticky="w", padx=8)
        tipo.configure(command=lambda valor: ayuda.configure(text=TIPOS[valor]))
        mensaje = ctk.CTkLabel(formulario, text="", wraplength=650)
        mensaje.grid(row=4, column=0, columnspan=4, padx=8, pady=(0, 8), sticky="w")
        mensaje.grid_remove()
        buscar = ctk.CTkEntry(self.contenido, placeholder_text="Buscar por clave, tipo o nombre")
        buscar.pack(fill="x", pady=(0, 8))
        tabla = ctk.CTkScrollableFrame(self.contenido, fg_color="white")
        tabla.pack(fill="both", expand=True)
        editando: dict[str, str | None] = {"clave": None}

        def actualizar() -> None:
            # Filtrar únicamente la presentación de las filas recibidas.
            consulta = buscar.get().strip().casefold()
            filas = [
                (f["clave"], f["tipo"], f["nombre"], f["precio"], f["atributo"])
                for f in self.controlador.estudios()
                if any(consulta in f[k].casefold() for k in ("clave", "tipo", "nombre"))
            ]
            self._llenar_tabla(tabla, ("Clave", "Tipo", "Nombre", "Precio", "Atributo"), filas,
                               (1, 1, 3, 1, 1), (("Editar", editar, TEAL), ("Eliminar", eliminar, ROJO)))

        def salir_de_edicion() -> None:
            """Dejar el formulario limpio y en modo 'registrar'."""
            editando["clave"] = None
            for campo in (nombre, precio, atributo):
                campo.delete(0, "end")
            tipo.configure(state="normal")
            tipo.set("HEM")
            ayuda.configure(text=TIPOS["HEM"])
            boton_guardar.configure(text="Registrar estudio")
            boton_cancelar.grid_remove()

        def editar(fila: tuple[str, ...]) -> None:
            clave, tipo_fila, nombre_fila, precio_fila, atributo_fila = fila
            salir_de_edicion()
            editando["clave"] = clave
            tipo.set(tipo_fila)
            tipo.configure(state="disabled")  # el tipo define la clase y la clave
            nombre.insert(0, nombre_fila)
            precio.insert(0, precio_fila)
            atributo.insert(0, atributo_fila)
            ayuda.configure(text=f"Editando {clave}: el tipo y la clave no se pueden cambiar.")
            boton_guardar.configure(text="Guardar cambios")
            boton_cancelar.grid()
            mensaje.grid_remove()

        def guardar() -> None:
            try:
                # Convertir entradas; las reglas del dominio quedan en el servicio.
                valor_precio, valor_atributo = float(precio.get()), int(atributo.get())
            except ValueError:
                self._avisar(mensaje, "El precio debe ser un número y el atributo un entero.", False)
                return
            clave = editando["clave"]
            try:
                if clave is None:
                    clave = self.controlador.alta_estudio(
                        tipo.get(), nombre.get(), valor_precio, valor_atributo)
                    texto = f"Estudio registrado: {clave}"
                else:
                    self.controlador.modificar_estudio(clave, nombre.get(), valor_precio, valor_atributo)
                    texto = f"Estudio {clave} actualizado."
            except Exception as error:  # la UI sólo muestra el mensaje del dominio
                self._avisar(mensaje, self._texto_error(error), False)
                return
            salir_de_edicion()
            buscar.delete(0, "end")
            actualizar()
            self._avisar(mensaje, texto, True)

        def eliminar(fila: tuple[str, ...]) -> None:
            def confirmado() -> None:
                try:
                    self.controlador.eliminar_estudio(fila[0])
                except Exception as error:  # p. ej. el estudio está usado en una orden
                    self._avisar(mensaje, self._texto_error(error), False)
                    return
                if editando["clave"] == fila[0]:
                    salir_de_edicion()
                actualizar()
                self._avisar(mensaje, f"Estudio {fila[0]} eliminado.", True)

            self._confirmar(f"¿Eliminar el estudio {fila[0]} ({fila[2]})?", confirmado)

        boton_guardar = ctk.CTkButton(formulario, text="Registrar estudio", command=guardar, fg_color=TEAL)
        boton_guardar.grid(row=3, column=0, columnspan=2, padx=8, pady=(8, 12), sticky="w")
        boton_cancelar = ctk.CTkButton(formulario, text="Cancelar edición", command=salir_de_edicion,
                                       fg_color=GRIS)
        boton_cancelar.grid(row=3, column=1, columnspan=2, padx=8, pady=(8, 12), sticky="w")
        boton_cancelar.grid_remove()
        buscar.bind("<KeyRelease>", lambda evento: actualizar())
        actualizar()

    # ------------------------------------------------------------ Pacientes
    def mostrar_pacientes(self) -> None:
        """Pacientes: altas, edición y eliminación mediante el controlador."""
        formulario = ctk.CTkFrame(self.contenido, fg_color="white")
        formulario.pack(fill="x", pady=(0, 15))
        nombre = ctk.CTkEntry(formulario, placeholder_text="Nombre completo")
        correo = ctk.CTkEntry(formulario, placeholder_text="correo@ejemplo.mx")
        nivel = ctk.CTkOptionMenu(formulario, values=list(NIVELES))
        nivel.set(NIVELES[0])
        for i, (titulo, campo) in enumerate(zip(
                ("Nombre", "Correo", "Nivel"), (nombre, correo, nivel),
        )):
            formulario.grid_columnconfigure(i, weight=1)
            ctk.CTkLabel(formulario, text=titulo).grid(
                row=0, column=i, padx=8, pady=(10, 0), sticky="w")
            campo.grid(row=1, column=i, padx=8, pady=5, sticky="ew")
        aviso_edicion = ctk.CTkLabel(formulario, text="", text_color=AZUL)
        aviso_edicion.grid(row=2, column=0, columnspan=3, padx=8, sticky="w")
        aviso_edicion.grid_remove()
        mensaje = ctk.CTkLabel(formulario, text="", wraplength=650)
        mensaje.grid(row=4, column=0, columnspan=3, padx=8, pady=(0, 8), sticky="w")
        mensaje.grid_remove()
        buscar = ctk.CTkEntry(self.contenido, placeholder_text="Buscar por clave, nombre o correo")
        buscar.pack(fill="x", pady=(0, 8))
        tabla = ctk.CTkScrollableFrame(self.contenido, fg_color="white")
        tabla.pack(fill="both", expand=True)
        editando: dict[str, str | None] = {"clave": None}

        def actualizar() -> None:
            consulta = buscar.get().strip().casefold()
            filas = [
                (f["clave"], f["nombre"], f["correo"], f["nivel"])
                for f in self.controlador.pacientes()
                if any(consulta in f[k].casefold() for k in ("clave", "nombre", "correo"))
            ]
            self._llenar_tabla(tabla, ("Clave", "Nombre", "Correo", "Nivel"), filas, (1, 3, 3, 1),
                               (("Editar", editar, TEAL), ("Eliminar", eliminar, ROJO)))

        def salir_de_edicion() -> None:
            editando["clave"] = None
            for campo in (nombre, correo):
                campo.delete(0, "end")
            nivel.set(NIVELES[0])
            aviso_edicion.grid_remove()
            boton_guardar.configure(text="Registrar paciente")
            boton_cancelar.grid_remove()

        def editar(fila: tuple[str, ...]) -> None:
            clave, nombre_fila, correo_fila, nivel_fila = fila
            salir_de_edicion()
            editando["clave"] = clave
            nombre.insert(0, nombre_fila)
            correo.insert(0, correo_fila)
            nivel.set(nivel_fila)
            aviso_edicion.configure(text=f"Editando {clave}: la clave no se puede cambiar.")
            aviso_edicion.grid()
            boton_guardar.configure(text="Guardar cambios")
            boton_cancelar.grid()
            mensaje.grid_remove()

        def guardar() -> None:
            clave = editando["clave"]
            try:
                if clave is None:
                    clave = self.controlador.alta_paciente(nombre.get(), correo.get(), nivel.get())
                    texto = f"Paciente registrado: {clave}"
                else:
                    self.controlador.modificar_paciente(clave, nombre.get(), correo.get(), nivel.get())
                    texto = f"Paciente {clave} actualizado."
            except Exception as error:  # la UI sólo muestra el mensaje del dominio
                self._avisar(mensaje, self._texto_error(error), False)
                return
            salir_de_edicion()
            buscar.delete(0, "end")
            actualizar()
            self._avisar(mensaje, texto, True)

        def eliminar(fila: tuple[str, ...]) -> None:
            def confirmado() -> None:
                try:
                    self.controlador.eliminar_paciente(fila[0])
                except Exception as error:  # p. ej. el paciente tiene órdenes
                    self._avisar(mensaje, self._texto_error(error), False)
                    return
                if editando["clave"] == fila[0]:
                    salir_de_edicion()
                actualizar()
                self._avisar(mensaje, f"Paciente {fila[0]} eliminado.", True)

            self._confirmar(f"¿Eliminar al paciente {fila[0]} ({fila[1]})?", confirmado)

        boton_guardar = ctk.CTkButton(formulario, text="Registrar paciente", command=guardar,
                                      fg_color=TEAL)
        boton_guardar.grid(row=3, column=0, padx=8, pady=(8, 12), sticky="w")
        boton_cancelar = ctk.CTkButton(formulario, text="Cancelar edición", command=salir_de_edicion,
                                       fg_color=GRIS)
        boton_cancelar.grid(row=3, column=1, padx=8, pady=(8, 12), sticky="w")
        boton_cancelar.grid_remove()
        buscar.bind("<KeyRelease>", lambda evento: actualizar())
        actualizar()

    # -------------------------------------------------------------- Órdenes
    def mostrar_ordenes(self) -> None:
        """Órdenes: abrir, agregar o quitar líneas, cambiar estado y eliminar."""
        c = self.controlador
        panel = ctk.CTkFrame(self.contenido, fg_color="transparent")
        panel.pack(fill="x", pady=(0, 10))
        panel.grid_columnconfigure((0, 1), weight=1, uniform="ordenes")

        # Separar la creación de órdenes de las operaciones sobre una orden existente.
        def seccion(titulo: str, fila: int, columna: int, ancho: int = 1):
            caja = ctk.CTkFrame(panel, fg_color="white")
            caja.grid(row=fila, column=columna, columnspan=ancho,
                      padx=4, pady=4, sticky="nsew")
            caja.grid_columnconfigure(0, weight=1)
            ctk.CTkLabel(caja, text=titulo, text_color=AZUL,
                         font=("Arial", 15, "bold")).grid(row=0, column=0, columnspan=2,
                                                          padx=10, pady=(8, 4), sticky="w")
            return caja

        nueva = seccion("1. Crear nueva orden", 0, 0)
        paciente_menu = ctk.CTkOptionMenu(nueva, values=self._opciones(c.pacientes(), "clave", "nombre"), dynamic_resizing=False, width=120)
        paciente_menu.grid(row=1, column=0, columnspan=2, padx=10, pady=4, sticky="ew")

        seleccion = seccion("2. Seleccionar orden existente", 0, 1)
        orden_menu = ctk.CTkOptionMenu(seleccion, values=self._opciones(c.ordenes(), "clave", "paciente"), dynamic_resizing=False, width=120)
        orden_menu.grid(row=1, column=0, columnspan=2, padx=10, pady=4, sticky="ew")
        estado_actual = ctk.CTkLabel(seleccion, text="", text_color=AZUL)
        estado_actual.grid(row=2, column=0, columnspan=2, padx=10, pady=4, sticky="w")

        estudios = seccion("3. Administrar estudios", 1, 0)
        estudio_menu = ctk.CTkOptionMenu(estudios, values=self._opciones(c.estudios(), "clave", "nombre"), dynamic_resizing=False, width=120)
        estudio_menu.grid(row=1, column=0, padx=(10, 4), pady=4, sticky="ew")
        dias = ctk.CTkEntry(estudios, placeholder_text="Días", width=65)
        dias.grid(row=1, column=1, padx=(4, 10), pady=4, sticky="ew")
        linea_menu = ctk.CTkOptionMenu(estudios, values=["(sin líneas)"], dynamic_resizing=False, width=120)
        linea_menu.grid(row=3, column=0, columnspan=2, padx=10, pady=4, sticky="ew")

        estados = seccion("4. Cambiar estado", 1, 1)
        estado_menu = ctk.CTkOptionMenu(estados, values=list(ESTADOS), dynamic_resizing=False, width=120)
        estado_menu.set(ELIGE_ESTADO)
        estado_menu.grid(row=1, column=0, columnspan=2, padx=10, pady=4, sticky="ew")
        ctk.CTkLabel(estados, text="ABIERTA → EN_CURSO → CERRADA\nTambién puedes cancelar según el estado.", justify="left", wraplength=240).grid(row=3, column=0, columnspan=2, padx=10, pady=4, sticky="w")

        mensaje = ctk.CTkLabel(panel, text="", wraplength=650)
        mensaje.grid(row=2, column=0, columnspan=2, padx=10, pady=4, sticky="w")
        mensaje.grid_remove()
        tabla = ctk.CTkScrollableFrame(self.contenido, fg_color="white")
        tabla.pack(fill="both", expand=True)
        lineas_vistas: list[str] = []

        def refrescar_lineas() -> None:
            """Llenar el menú 'Quitar línea' con las líneas de la orden elegida."""
            orden = self._clave_de(orden_menu)
            datos = c.lineas(orden) if orden else []
            actual = next((o for o in c.ordenes() if o["clave"] == orden), None)
            estado_actual.configure(text=f"Estado actual: {actual['estado']}" if actual else "Sin orden seleccionada")
            lineas_vistas[:] = [
                f"{int(d['posicion']) + 1}. {d['estudio']} · {d['nombre']} ({d['dias']} d)"
                for d in datos
            ]
            valores = lineas_vistas or ["(sin líneas)"]
            linea_menu.configure(values=valores)
            linea_menu.set(valores[0])

        def refrescar(seleccion: str | None = None) -> None:
            ordenes = c.ordenes()
            valores = self._opciones(ordenes, "clave", "paciente")
            actual = seleccion or self._clave_de(orden_menu)
            orden_menu.configure(values=valores)
            orden_menu.set(next((v for v in valores if v.split(" ")[0] == actual), valores[0]))
            refrescar_lineas()
            self._llenar_tabla(
                tabla, ("Clave", "Paciente", "Fecha", "Estado", "Líneas", "Total"),
                [(o["clave"], o["paciente"], o["fecha"], o["estado"], o["lineas"], o["total"])
                 for o in ordenes],
                (1, 3, 2, 2, 1, 2),
                (("Eliminar", eliminar, ROJO),),
            )

        def abrir() -> None:
            paciente = self._clave_de(paciente_menu)
            if paciente is None:
                self._avisar(mensaje, "Primero registra un paciente.", False)
                return
            try:
                clave = c.abrir(paciente)
            except Exception as error:  # la UI sólo muestra el mensaje del dominio
                self._avisar(mensaje, self._texto_error(error), False)
                return
            refrescar(clave)
            self._avisar(mensaje, f"Orden abierta: {clave}", True)

        def agregar() -> None:
            orden, estudio = self._clave_de(orden_menu), self._clave_de(estudio_menu)
            if orden is None or estudio is None:
                self._avisar(mensaje, "Elige una orden y un estudio.", False)
                return
            try:
                valor_dias = int(dias.get())
            except ValueError:
                self._avisar(mensaje, "Los días deben ser un número entero.", False)
                return
            try:
                c.agregar(orden, estudio, valor_dias)
            except Exception as error:  # la UI sólo muestra el mensaje del dominio
                self._avisar(mensaje, self._texto_error(error), False)
                return
            dias.delete(0, "end")
            refrescar(orden)
            self._avisar(mensaje, f"Línea agregada a {orden}.", True)

        def quitar() -> None:
            orden = self._clave_de(orden_menu)
            if orden is None or linea_menu.get() not in lineas_vistas:
                self._avisar(mensaje, "La orden elegida no tiene líneas que quitar.", False)
                return
            try:
                c.quitar_linea(orden, lineas_vistas.index(linea_menu.get()))
            except Exception as error:  # p. ej. la orden ya no está ABIERTA
                self._avisar(mensaje, self._texto_error(error), False)
                return
            refrescar(orden)
            self._avisar(mensaje, f"Línea quitada de {orden}.", True)

        def cambiar() -> None:
            orden = self._clave_de(orden_menu)
            if orden is None or estado_menu.get() not in ESTADOS:
                self._avisar(mensaje, "Elige una orden y el nuevo estado.", False)
                return
            nuevo = estado_menu.get()
            try:
                c.cambiar(orden, nuevo)
            except Exception as error:  # la UI sólo muestra el mensaje del dominio
                self._avisar(mensaje, self._texto_error(error), False)
                return
            estado_menu.set(ELIGE_ESTADO)
            refrescar(orden)
            self._avisar(mensaje, f"{orden} ahora está {nuevo}.", True)

        def eliminar(fila: tuple[str, ...]) -> None:
            def confirmado() -> None:
                try:
                    c.eliminar_orden(fila[0])
                except Exception as error:  # la UI sólo muestra el mensaje del dominio
                    self._avisar(mensaje, self._texto_error(error), False)
                    return
                refrescar()
                self._avisar(mensaje, f"Orden {fila[0]} eliminada.", True)

            self._confirmar(
                f"¿Eliminar la orden {fila[0]} de {fila[1]} ({fila[3]})? Se borrarán también sus líneas.",
                confirmado)

        orden_menu.configure(command=lambda valor: refrescar_lineas())
        ctk.CTkButton(nueva, text="Crear orden", command=abrir, fg_color=TEAL).grid(
            row=2, column=0, columnspan=2, padx=10, pady=(4, 8), sticky="ew")
        ctk.CTkButton(estudios, text="Agregar estudio", command=agregar, fg_color=TEAL).grid(
            row=2, column=0, columnspan=2, padx=10, pady=4, sticky="ew")
        ctk.CTkButton(estudios, text="Quitar estudio", command=quitar, fg_color=ROJO).grid(
            row=4, column=0, columnspan=2, padx=10, pady=(4, 8), sticky="ew")
        ctk.CTkButton(estados, text="Aplicar estado", command=cambiar, fg_color=TEAL).grid(
            row=2, column=0, columnspan=2, padx=10, pady=4, sticky="ew")
        # Si el monitor cancela una orden mientras esta pantalla está abierta, se actualiza sola.
        self._al_evento = refrescar
        refrescar()

    # ------------------------------------------------------------- Reportes
    def mostrar_reportes(self) -> None:
        """Mostrar los reportes calculados por el servicio."""
        cuadricula = ctk.CTkFrame(self.contenido, fg_color="transparent")
        cuadricula.pack(fill="x")
        for i, (titulo, valor) in enumerate(self.controlador.reportes().items()):
            cuadricula.grid_columnconfigure(i % 2, weight=1)
            tarjeta = ctk.CTkFrame(cuadricula, fg_color="white")
            tarjeta.grid(row=i // 2, column=i % 2, padx=5, pady=5, sticky="nsew")
            ctk.CTkLabel(tarjeta, text=titulo, text_color=AZUL, font=("Arial", 16, "bold")).pack(
                anchor="w", padx=15, pady=(15, 0))
            ctk.CTkLabel(tarjeta, text=valor, text_color=TEAL, font=("Arial", 18, "bold"),
                         wraplength=330, justify="left").pack(anchor="w", padx=15, pady=(5, 15))
        ctk.CTkButton(self.contenido, text="Actualizar", fg_color=TEAL,
                      command=lambda: self.mostrar_pantalla("Reportes")).pack(anchor="w", pady=15)
        self._al_evento = lambda: self.mostrar_pantalla("Reportes")

    # -------------------------------------------------------------- Monitor
    def mostrar_monitor(self) -> None:
        """Eventos del monitor en vivo y revisión manual para la demostración."""
        barra = ctk.CTkFrame(self.contenido, fg_color="transparent")
        barra.pack(fill="x")
        resultado = ctk.CTkLabel(barra, text="")

        def revisar() -> None:
            canceladas, alertas = self.controlador.revisar()
            resultado.configure(text=f"Revisión manual: {canceladas} cancelada(s), {alertas} alerta(s).")

        ctk.CTkButton(barra, text="Revisar ahora", command=revisar, fg_color=TEAL).pack(side="left")
        resultado.pack(side="left", padx=15)
        self.mostrar_eventos()

    def mostrar_eventos(self) -> None:
        """Mostrar los eventos recibidos, sin acceder al hilo directamente."""
        ctk.CTkLabel(self.contenido, text="Eventos del laboratorio", text_color=AZUL,
                     font=("Arial", 18, "bold")).pack(anchor="w", pady=8)
        self.caja_eventos = ctk.CTkTextbox(self.contenido, height=180, fg_color="white",
                                           text_color="black")
        self.caja_eventos.pack(fill="both", expand=True)
        self.actualizar_eventos()

    def actualizar_eventos(self) -> None:
        self.caja_eventos.configure(state="normal")
        self.caja_eventos.delete("1.0", "end")
        self.caja_eventos.insert("end", "\n".join(self.historial) or "Sin eventos nuevos.")
        self.caja_eventos.configure(state="disabled")
        self.caja_eventos.see("end")

    def sondear(self) -> None:
        """Consumir la cola cada 500 ms desde el hilo gráfico."""
        eventos = self.controlador.pendientes()
        if eventos:
            self.historial.extend(eventos)
            if self.pantalla == "Inicio":
                self.mostrar_pantalla("Inicio")
            elif self.pantalla == "Monitor":
                self.actualizar_eventos()
            elif self._al_evento is not None:
                self._al_evento()
        self._sondeo = self.after(500, self.sondear)

    def cerrar(self) -> None:
        """Cancelar el sondeo antes de cerrar la ventana."""
        if self._sondeo is not None:
            self.after_cancel(self._sondeo)
        self.destroy()


def main() -> None:
    """Configurar y ejecutar la aplicación gráfica."""
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")
    # El controlador administra el ciclo de vida del servicio.
    from ..app.controlador import sesion_escritorio

    with sesion_escritorio() as controlador:
        ventana = VentanaPrincipal(controlador)
        ventana.mainloop()


if __name__ == "__main__":
    main()

