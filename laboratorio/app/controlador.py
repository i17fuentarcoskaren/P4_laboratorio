"""Capa de aplicación: puerto único entre la UI y el servicio.

La UI (escritorio o web) SÓLO importa este módulo: recibe y entrega tipos
simples (``str``, ``int``, ``float``, ``dict``) y nunca toca ``sqlite3``.
"""

from datetime import date, timedelta

from ..eventos.oyentes import OyenteCola
from ..modelo.actor import Nivel, Paciente
from ..modelo.elemento import Estudio
from ..servicio.servicio import ServicioLaboratorio
from contextlib import contextmanager
from collections.abc import Iterator


Fila = dict[str, str]

TIPOS: dict[str, str] = {
    "HEM": "Hematologia (parametros)",
    "QUI": "Quimica (analitos)",
    "IMG": "Imagen (cortes)",
}
ESTADOS: tuple[str, ...] = ("ABIERTA", "EN_CURSO", "CERRADA", "CANCELADA")
NIVELES: tuple[str, ...] = ("BASICO", "PLATA", "ORO")


class Controlador:
    """Adaptador de la UI: traduce eventos de interfaz a casos de uso."""

    def __init__(self, servicio: ServicioLaboratorio) -> None:
        self._s = servicio
        self.eventos = OyenteCola()
        servicio.suscribir(self.eventos)

    def estudios(self) -> list[Fila]:
        return [
            {
                "clave": e.clave,
                "tipo": e.tipo,
                "nombre": e.nombre,
                "precio": f"{e.precio_base:.2f}",
                "atributo": str(e.valor_atributo()),
            }
            for e in self._s.catalogo.ordenados("clave")
        ]

    def pacientes(self) -> list[Fila]:
        return [
            {"clave": a.clave, "nombre": a.nombre, "correo": a.correo, "nivel": str(a.nivel)}
            for a in self._s.pacientes()
        ]

    def ordenes(self) -> list[Fila]:
        return [
            {
                "clave": t.clave,
                "paciente": t.paciente.nombre,
                "fecha": t.fecha.isoformat(),
                "estado": t.estado,
                "lineas": str(len(t.lineas)),
                "total": f"{t.total():.2f}",
            }
            for t in self._s.ordenes()
        ]

    def alta_estudio(self, tipo: str, nombre: str, precio: float, valor: int) -> str:
        e = Estudio.crear(tipo, nombre, precio, valor)
        self._s.registrar_estudio(e)
        return e.clave

    def alta_paciente(self, nombre: str, correo: str, nivel: str) -> str:
        a = Paciente(nombre, correo, Nivel.desde_nombre(nivel))
        self._s.registrar_paciente(a)
        return a.clave

    def modificar_estudio(self, clave: str, nombre: str, precio: float, valor: int) -> None:
        self._s.modificar_estudio(clave, nombre, precio, valor)

    def eliminar_estudio(self, clave: str) -> None:
        self._s.eliminar_estudio(clave)

    def modificar_paciente(self, clave: str, nombre: str, correo: str, nivel: str) -> None:
        self._s.modificar_paciente(clave, nombre, correo, nivel)

    def eliminar_paciente(self, clave: str) -> None:
        self._s.eliminar_paciente(clave)

    def eliminar_orden(self, clave_orden: str) -> None:
        self._s.eliminar_orden(clave_orden)

    def lineas(self, clave_orden: str) -> list[Fila]:
        """Líneas de una orden, para elegir cuál quitar."""
        for t in self._s.ordenes():
            if t.clave == clave_orden:
                return [
                    {"posicion": str(i), "estudio": ln.estudio.clave,
                     "nombre": ln.estudio.nombre, "dias": str(ln.dias)}
                    for i, ln in enumerate(t.lineas)
                ]
        return []

    def quitar_linea(self, clave_orden: str, posicion: int) -> None:
        self._s.quitar_linea(clave_orden, posicion)

    def abrir(self, clave_paciente: str) -> str:
        return self._s.abrir(clave_paciente).clave

    def agregar(self, clave_orden: str, clave_estudio: str, dias: int) -> None:
        self._s.agregar_linea(clave_orden, clave_estudio, dias)

    def cambiar(self, clave_orden: str, estado: str) -> None:
        self._s.cambiar_estado(clave_orden, estado)

    def revisar(self) -> tuple[int, int]:
        return self._s.revisar()

    def reportes(self) -> dict[str, str]:
        """Reportes del servicio con texto legible (una línea por elemento)."""
        conteo = "\n".join(f"{e}: {n}" for e, n in self._s.conteo_por_estado().items())
        ingresos = "\n".join(f"{t}: {m:.2f}" for t, m in self._s.ingresos_por_tipo().items())
        top = "\n".join(f"{i}. {k} ({n} uso(s))" for i, (k, n) in enumerate(self._s.top_estudios(), 1))
        return {
            "Conteo por estado": conteo or "Sin órdenes",
            "Ingresos por tipo": ingresos or "Sin ingresos",
            "Top estudios": top or "Sin datos",
            "Ticket promedio": f"{self._s.ticket_promedio():.2f}",
        }

    def pendientes(self) -> list[str]:
        """Eventos acumulados por otros hilos (se consumen en el hilo de la UI)."""
        return [f"{e}: {d}" for e, d in self.eventos.pendientes()]


def poblar_demo(servicio: ServicioLaboratorio) -> None:
    """Datos mínimos exigidos: 6 estudios, 3 pacientes y 4 ordenes (una por estado)."""
    if servicio.catalogo.todos():
        return
    ejemplos = [
        Estudio.crear("HEM", "Biometría hemática", 180.0, 24),
        Estudio.crear("HEM", "Tiempos de coagulación", 220.0, 8),
        Estudio.crear("QUI", "Química de 6 elementos", 250.0, 6),
        Estudio.crear("QUI", "Perfil lipídico", 300.0, 5),
        Estudio.crear("IMG", "Tomografía simple", 1500.0, 120),
        Estudio.crear("IMG", "Radiografía de tórax", 400.0, 2),
    ]
    for e in ejemplos:
        servicio.registrar_estudio(e)
    actores = [
        Paciente.desde_texto("María López;maria0@ejemplo.mx;BASICO"),
        Paciente.desde_texto("José Hernández;jose1@ejemplo.mx;PLATA"),
        Paciente.desde_texto("Convenio Escolar;convenio2@ejemplo.mx;ORO"),
    ]
    for a in actores:
        servicio.registrar_paciente(a)
    abierta = servicio.abrir(actores[0].clave)
    servicio.agregar_linea(abierta.clave, ejemplos[0].clave, 1)
    en_curso = servicio.abrir(actores[1].clave)
    servicio.agregar_linea(en_curso.clave, ejemplos[2].clave, 2)
    servicio.cambiar_estado(en_curso.clave, "EN_CURSO")
    cerrada = servicio.abrir(actores[2].clave)
    servicio.agregar_linea(cerrada.clave, ejemplos[4].clave, 3)
    servicio.agregar_linea(cerrada.clave, ejemplos[1].clave, 1)
    servicio.cambiar_estado(cerrada.clave, "EN_CURSO")
    servicio.cambiar_estado(cerrada.clave, "CERRADA")
    cancelada = servicio.abrir(actores[0].clave)
    servicio.cambiar_estado(cancelada.clave, "CANCELADA")


def reloj_demo() -> date:
    """Reloj de ejemplo desplazado; útil para observar el monitor en la UI."""
    return date.today() + timedelta(days=ServicioLaboratorio.PLAZO + 1)


@contextmanager
def sesion_escritorio() -> Iterator[Controlador]:
    """Administrar el servicio durante la ejecución de la interfaz."""

    # Abrir la base de datos persistente.
    with ServicioLaboratorio("datos.db") as servicio:

        # Crear el controlador sin cargar datos de demostración.
        controlador = Controlador(servicio)

        # Iniciar el monitor cada 5 segundos.
        servicio.iniciar_monitor(periodo=5.0)

        # Entregar el controlador a la interfaz.
        yield controlador