"""E15–E16 y E12. Fachada única del dominio Laboratorio de análisis clínicos.

Referencias: p23_contexto3.py (``__enter__``/``__exit__``), jerarquia13.py
(clase anidada ``Monitor``), thread07.py (hilo como clase), construccion09.py.
"""

import threading
from collections.abc import Callable
from datetime import date
from pathlib import Path
from functools import wraps
from types import TracebackType
from typing import ClassVar

from ..concurrencia.tarea import TareaPeriodica
from ..eventos.oyentes import Oyente
from ..modelo.actor import Nivel, Paciente
from ..modelo.catalogo import CarteraEstudios
from ..modelo.elemento import Estudio
from ..modelo.transaccion import Orden
from ..persistencia import respaldo
from ..persistencia.conexion import abrir
from ..persistencia.repositorios import (
    RepositorioEstudio,
    RepositorioOrden,
    RepositorioPaciente,
)


def _sincronizado(metodo):
    """Serializar operaciones SQLite entre interfaz y monitor."""
    @wraps(metodo)
    def ejecutar(self, *args, **kwargs):
        with self._candado_bd:
            return metodo(self, *args, **kwargs)
    return ejecutar


class ServicioLaboratorio:
    """Fachada: casos de uso, eventos, monitor y reportes."""

    #Numero max de días que una orden pertence en estado EN_CURSO antes de considerarse demorada.
    PLAZO: ClassVar[int] = 2
    """Días máximos que una orden puede permanecer EN_CURSO."""

    class Monitor(TareaPeriodica):
        """Hilo vigilante: clase anidada con referencia explícita a su servicio."""

        def __init__(self, servicio: "ServicioLaboratorio", periodo: float) -> None:
            # TODO E12: implementar `ServicioLaboratorio.Monitor.__init__`
            #Inicializar TareaPeriodica y guardar referencia
            #Inicializar el hilo periodico
            super().__init__(
                periodo=periodo,
                nombre="MonitorLaboratorio",
            )

            #Guardar una referencia al servicio
            self._servicio = servicio

            #raise NotImplementedError

        def ejecutar(self) -> None:
            # TODO E12: implementar `ServicioLaboratorio.Monitor.ejecutar`
            #Ejecutar la revision periodica sobre el servicio
            self._servicio.revisar()

    def __init__(
            self,
            ruta_bd: str = ":memory:",
            reloj: Callable[[], date] = date.today,
    ) -> None:
        """``reloj`` inyectable para pruebas deterministas."""
        #Guardar la ruta de la base de datos
        self._ruta_bd = ruta_bd
        #Guardar la función que proporciona la fecha actual
        self._reloj = reloj
        #Lista de objetos interesados en recibir eventos
        self._oyentes: list[Oyente] = []
        #Candado para proteger la list de oyentes
        self._candado = threading.Lock()
        self._candado_bd = threading.RLock()
        #Inicialmente no existe ningun monitor
        self._monitor: ServicioLaboratorio.Monitor | None = None
        #Crear el catalogo en memoria
        self.catalogo = CarteraEstudios()

    # ---------------------------------------------------------------- ciclo de vida
    def __enter__(self) -> "ServicioLaboratorio":
        # TODO E15: implementar `ServicioLaboratorio.__enter__`
        #Abrir conexión SQLite, inicializar repositorios y cargar el catalogo

        #Abrir la conexión con la base de datos
        self._conn = abrir(self._ruta_bd)

        #Crear el repositorio de estudios utilizando la conexión abierta
        self._repo_estudios = RepositorioEstudio(
            self._conn)

        #Crear el repositorio de pacientes utilizando la misma conexión
        self._repo_pacientes = RepositorioPaciente(
            self._conn)

        #Crear el repositorio de ordenes
        self._repo_ordenes = RepositorioOrden(
            self._conn,
            self._repo_estudios,
            self._repo_pacientes,
        )

        #Obtener los estudios que ya existen en la base de datos
        estudios_guardados = self._repo_estudios.todos()

        #Si existen estudios persistidos, cargarlos en el cátalogo que está en memoria.
        if estudios_guardados:
            self.catalogo.agregar(
                *estudios_guardados
            )

        #Devolver el propio servicio
        return self
        #raise NotImplementedError

    def __exit__(
            self,
            tipo: type[BaseException] | None,
            valor: BaseException | None,
            traza: TracebackType | None,
    ) -> None:
        # TODO E15: implementar `ServicioLaboratorio.__exit__`
        #Antes de cerrar la base de datos, detener cualquier monitor que siga ejecutandose
        self.detener_monitor()

        #Verificar que la conexión exista antes de intentar cerrarla
        if (
                hasattr(self, "_conn")
                and self._conn is not None
        ):
            self._conn.close()

        #raise NotImplementedError

    # ---------------------------------------------------------------- eventos
    def suscribir(self, oyente: Oyente) -> None:
        # TODO E15: implementar `ServicioLaboratorio.suscribir`
        #Registrar oyente para notificaciones de eventos

        #Proteger la lsita de oyentes utilizand el candado
        with self._candado:
            #Evitar registrar dos veces al mismo oyente
            if oyente not in self._oyentes:
                self._oyentes.append(oyente)

        #raise NotImplementedError

    def _emitir(self, evento: str, detalle: str) -> None:
        # TODO E15: implementar `ServicioLaboratorio._emitir`
        #Notificar a todos los oyentes

        # Crear una copia de la lista mientras se tiene el candado
        with self._candado:
            oyentes_copia = list(self._oyentes)

        #Notificar fuera del candado

        for oyente in oyentes_copia:
            oyente.notificar(
                evento,
                detalle,
            )
        #raise NotImplementedError

    # ---------------------------------------------------------------- casos de uso
    @_sincronizado
    def registrar_estudio(self, estudio: Estudio) -> None:
        # TODO E15: implementar `ServicioLaboratorio.registrar_estudio`
        #Guardar en catalogo y persistir en SQLite

        # #Agregar el estudio al catalogo en memoria
        self.catalogo.agregar(estudio)

        #Guardar el estudio en la base de datos
        self._repo_estudios.guardar(estudio)

        #Informar a los oyentes que se registró un nuevo estudio
        self._emitir(
            "ESTUDIO_REGISTRADO",
            f"{estudio.clave}: {estudio.nombre}", )
        #raise NotImplementedError

    @_sincronizado
    def registrar_paciente(self, paciente: Paciente) -> None:
        # TODO E15: implementar `ServicioLaboratorio.registrar_paciente`
        #Persistir paciente y emitir evento

        #Guardar el paciente en la base de datos
        self._repo_pacientes.guardar(paciente)

        #Notificar el registro del paciente
        self._emitir(
            "PACIENTE_REGISTRADO",
            f"{paciente.clave}: {paciente.nombre}",)
        #raise NotImplementedError

    @_sincronizado
    def pacientes(self) -> list[Paciente]:
        # TODO E15: implementar `ServicioLaboratorio.pacientes`
        #Listar todos los pacientes registrados

        #Recuperar todos los pacientes almacenados en la base de datos.
        return self._repo_pacientes.todos()
        #raise NotImplementedError

    @_sincronizado
    def abrir(self, clave_paciente: str) -> Orden:
        """Abre una orden con la fecha del reloj inyectado."""
        # TODO E15: implementar `ServicioLaboratorio.abrir`
        #Recuperar paciente, crear orden con fecha actual, perssitr y notificar

        #Buscar el paciente por su clave y si no existe, el repositorio debe de lanzar KeyError
        paciente = self._repo_pacientes.obtener(clave_paciente)
        if paciente is None:
            raise KeyError(clave_paciente)

        #Crear una nueva orden utilizando la fecha proporcionada por el reloj
        orden = Orden(
            paciente=paciente,
            fecha=self._reloj(),
        )
        #Guardar laorden en SQLite
        self._repo_ordenes.guardar(orden)

        #Notificar que se abrió una orden nueva
        self._emitir(
            "ORDEN_ABIERTA",
            f"{orden.clave} para {paciente.clave}", )

        #Devolver la orden creada
        return orden

        #raise NotImplementedError

    @_sincronizado
    def agregar_linea(self, clave_orden: str, clave_estudio: str, dias: int) -> Orden:
        # TODO E15: implementar `ServicioLaboratorio.agregar_linea`
        #Obtener orden y estudio, agregar linea, persistir cambios y emitir evento

        #Buscar la orden existente
        orden = self._requerir(clave_orden)

        #Buscar el estudio en el catálogo
        estudio = self.catalogo.obtener(
            clave_estudio)

        #Agregar el estudio como una linea de la orden
        orden.agregar(
            estudio,
            dias,)

        #Persistir la orden actualizada
        self._repo_ordenes.guardar(orden)

        #Informar que se agregó una linea
        self._emitir(
            "LINEA_AGREGADA",
            f"{orden.clave} + {estudio.clave} ({dias}d)",)

        #Devolver la orden modificada
        return orden
        #raise NotImplementedError

    @_sincronizado
    def cambiar_estado(self, clave_orden: str, nuevo: str) -> Orden:
        # TODO E15: implementar `ServicioLaboratorio.cambiar_estado`
        #Aplicar transición de estado, persistir y emitir evento

        #Obtener la orden
        orden = self._requerir(clave_orden)

        #Intentar realizar la transición
        orden.cambiar_estado(nuevo)

        #Guardar el nuevo estado en la base de datos
        self._repo_ordenes.guardar(orden)

        # Notificar el cambio de estado.
        self._emitir(
            "ESTADO_CAMBIADO",
            f"{orden.clave} -> {nuevo}",)

        # Devolver la orden actualizada.
        return orden

    @_sincronizado
    def ordenes(self, estado: str | None = None) -> list[Orden]:
        """Todas o sólo las del estado indicado."""
        # TODO E15: implementar `ServicioLaboratorio.ordenes`
        #Obtener órdenes y filtrar por estado si se especifica

        #Obtener todas las óirdenes almacenadas
        todas = self._repo_ordenes.todos()

        #Si no se especificó un estado, devolver todas las órdenes
        if estado is None:
            return todas

        #Si se especificó un estado, devolver unicamente las ordenes que tenfan ese estado
        return [
            orden
            for orden in todas
            if orden.estado == estado
        ]

    def _requerir(self, clave: str) -> Orden:
        # TODO E15: implementar `ServicioLaboratorio._requerir`
        #Obtener uan orden existente por clave
        #Buscar y devolver la orden
        orden = self._repo_ordenes.obtener(clave)
        if orden is None:
            raise KeyError(clave)
        return orden
        #raise NotImplementedError

    @_sincronizado
    def eliminar_paciente(self, clave: str) -> None:
        """Conservar pacientes que tienen historial de órdenes."""
        if any(o.paciente.clave == clave for o in self.ordenes()):
            raise ValueError("No se puede eliminar: el paciente tiene órdenes asociadas.")
        self._repo_pacientes.eliminar(clave)
        self._emitir("PACIENTE_ELIMINADO", clave)

    @_sincronizado
    def eliminar_estudio(self, clave: str) -> None:
        """Eliminar de SQLite y del catálogo si no se utiliza."""
        self.catalogo.obtener(clave)
        if any(l.estudio.clave == clave for o in self.ordenes() for l in o.lineas):
            raise ValueError("No se puede eliminar: el estudio está asociado a una orden.")
        self._repo_estudios.eliminar(clave)
        self.catalogo.quitar(clave)
        self._emitir("ESTUDIO_ELIMINADO", clave)

    @_sincronizado
    def eliminar_orden(self, clave: str) -> None:
        """Eliminar órdenes abiertas o canceladas y sus líneas."""
        orden = self._requerir(clave)
        if orden.estado not in (Orden.ABIERTA, Orden.CANCELADA):
            raise ValueError("Sólo se pueden eliminar órdenes abiertas o canceladas.")
        self._repo_ordenes.eliminar(clave)
        self._emitir("ORDEN_ELIMINADA", clave)

    @_sincronizado
    def modificar_paciente(self, clave: str, nombre: str, correo: str, nivel: str) -> None:
        if self._repo_pacientes.obtener(clave) is None:
            raise KeyError(clave)
        paciente = Paciente(nombre, correo, Nivel.desde_nombre(nivel), clave)
        self._repo_pacientes.guardar(paciente)
        self._emitir("PACIENTE_MODIFICADO", clave)

    @_sincronizado
    def modificar_estudio(self, clave: str, nombre: str, precio: float, valor: int) -> None:
        anterior = self.catalogo.obtener(clave)
        estudio = Estudio.crear(anterior.tipo, nombre, precio, valor, clave)
        self._repo_estudios.guardar(estudio)
        self.catalogo.quitar(clave)
        self.catalogo.agregar(estudio)
        self._emitir("ESTUDIO_MODIFICADO", clave)

    @_sincronizado
    def quitar_linea(self, clave_orden: str, posicion: int) -> None:
        orden = self._requerir(clave_orden)
        if orden.estado != Orden.ABIERTA:
            raise ValueError("Sólo se pueden quitar líneas de órdenes abiertas.")
        if not 0 <= posicion < len(orden.lineas):
            raise ValueError("Posición de línea inválida.")
        # La orden recuperada es local a esta operación sincronizada.
        orden._lineas.pop(posicion)
        self._repo_ordenes.guardar(orden)
        self._emitir("LINEA_ELIMINADA", clave_orden)

    # ---------------------------------------------------------------- monitor
    @_sincronizado
    def revisar(self) -> tuple[int, int]:
        """Reglas del monitor; devuelve (canceladas, alertas emitidas).

        1. ABIERTA sin líneas con antigüedad >= 1 día → CANCELADA.
        2. EN_CURSO con antigüedad > PLAZO y sin alerta previa → alerta ÚNICA
           (el indicador ``alertada`` se persiste).
        """
        # E12: evaluar las reglas de vigilancia sobre las órdenes
        hoy = self._reloj()

        canceladas = 0
        alertas = 0

        for orden in self._repo_ordenes.todos():
            antiguedad = orden.antiguedad(hoy)

            # Regla 1: ABIERTA + sin líneas + antigüedad >= 1 día -> CANCELADA
            if (
                    orden.estado == Orden.ABIERTA
                    and len(orden.lineas) == 0
                    and antiguedad >= 1
            ):
                orden.cambiar_estado(Orden.CANCELADA)
                self._repo_ordenes.guardar(orden)
                self._emitir("CANCELACION", orden.clave)
                canceladas += 1

            # Regla 2: EN_CURSO + antigüedad > PLAZO + sin alerta previa -> ALERTA
            elif (
                    orden.estado == Orden.EN_CURSO
                    and antiguedad > self.PLAZO
                    and not orden.alertada
            ):
                orden.alertada = True
                self._repo_ordenes.guardar(orden)
                self._emitir("ALERTA", orden.clave)
                alertas += 1
        #Devolver una tupla con el número de órdenes canceladas 9y el número de alertas emitidas.
        return canceladas, alertas

    def iniciar_monitor(self, periodo: float = 60.0) -> None:
        # TODO E12: implementar `ServicioLaboratorio.iniciar_monitor`
        #Si ya existe un monitor ejecutandose, no crear otro
        if (
                self._monitor is not None
                and self._monitor.is_alive()
        ):
            return
        #Crear el monitor
        self._monitor = self.Monitor(
            servicio=self,
            periodo=periodo,
        )
        # Iniciar el hilo
        self._monitor.start()
        #raise NotImplementedError

    def detener_monitor(self) -> None:
        # TODO E12: implementar `ServicioLaboratorio.detener_monitor`7
        #Si existe un monitor, solicitar su detención
        if self._monitor is not None:
            self._monitor.detener()
            # Esperar a que termine el hilo antes de cerrar SQLite.
            self._monitor.join()

            # El monitor ya terminó, eliminar la referencia.
            self._monitor = None

    @property
    def monitor(self) -> "ServicioLaboratorio.Monitor | None":
        return self._monitor

    # ---------------------------------------------------------------- respaldo
    @_sincronizado
    def respaldar(self, ruta: str | Path) -> int:
        # TODO E14: implementar `ServicioLaboratorio.respaldar`
        #Obtener todas las órdenes y enviarlas al módulo de respaldo

        #Recuperar todas las órdenes almacenadas
        ordenes = self._repo_ordenes.todos()

        #Crear el respaldo utilizando la funcion respaldar
        return respaldo.respaldar(ruta, ordenes)
        #raise NotImplementedError

    # ---------------------------------------------------------------- reportes
    @_sincronizado
    def conteo_por_estado(self) -> dict[str, int]:
        """Número de ordenes por estado (los 4 estados siempre presentes)."""
        # TODO E16: implementar `ServicioLaboratorio.conteo_por_estado`
        # Inicializar los cuatro estados, incluso si no tienen órdenes.
        conteo = {estado: 0 for estado in Orden.TRANSICIONES}
        for orden in self.ordenes():
            conteo[orden.estado] += 1
        return conteo

    @_sincronizado
    def ingresos_por_tipo(self) -> dict[str, float]:
        """Suma de importes de ordenes CERRADAS agrupada por tipo de estudio."""
        # TODO E16: implementar `ServicioLaboratorio.ingresos_por_tipo`
        # Acumular importes netos de las líneas de órdenes cerradas.
        ingresos: dict[str, float] = {}
        for orden in self.ordenes(Orden.CERRADA):
            for linea in orden.lineas:
                tipo = linea.estudio.tipo
                ingresos[tipo] = ingresos.get(tipo, 0.0) + linea.importe() * (1.0 - orden.paciente.descuento())
        return {tipo: round(importe, 2) for tipo, importe in ingresos.items()}

    @_sincronizado
    def top_estudios(self, n: int = 3) -> list[tuple[str, int]]:
        """Los ``n`` estudios más usados (clave, días acumulados), descendente."""
        # TODO E16: implementar `ServicioLaboratorio.top_estudios`
        # Acumular días por clave en todas las órdenes.
        cuentas: dict[str, int] = {}
        for orden in self.ordenes():
            for linea in orden.lineas:
                clave = linea.estudio.clave
                cuentas[clave] = cuentas.get(clave, 0) + linea.dias
        return sorted(cuentas.items(), key=lambda par: (-par[1], par[0]))[:n]

    @_sincronizado
    def ticket_promedio(self) -> float:
        """Promedio del total de las ordenes CERRADAS (0.0 si no hay)."""
        # TODO E16: implementar `ServicioLaboratorio.ticket_promedio`
        # Promediar los totales de las órdenes cerradas.
        cerradas = self.ordenes(Orden.CERRADA)
        if not cerradas:
            return 0.0
        return round(sum(orden.total() for orden in cerradas) / len(cerradas), 2)
