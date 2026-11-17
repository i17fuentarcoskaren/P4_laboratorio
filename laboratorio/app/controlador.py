"""Capa de aplicación: puerto único entre la UI y el servicio.

La UI (escritorio o web) SÓLO importa este módulo: recibe y entrega tipos
simples (``str``, ``int``, ``float``, ``dict``) y nunca toca ``sqlite3``.
"""

from datetime import date, timedelta

from ..eventos.oyentes import OyenteCola
from ..modelo.actor import Nivel, Paciente
from ..modelo.elemento import Estudio
from ..servicio.servicio import ServicioLaboratorio

Fila = dict[str, str]

TIPOS: dict[str, str] = {
    "HEM": "Hematologia (parametros)",
    "QUI": "Quimica (analitos)",
    "IMG": "Imagen (cortes)",
}
ESTADOS: tuple[str, ...] = ("ABIERTA", "EN_CURSO", "CERRADA", "CANCELADA")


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

    def abrir(self, clave_paciente: str) -> str:
        return self._s.abrir(clave_paciente).clave

    def agregar(self, clave_orden: str, clave_estudio: str, dias: int) -> None:
        self._s.agregar_linea(clave_orden, clave_estudio, dias)

    def cambiar(self, clave_orden: str, estado: str) -> None:
        self._s.cambiar_estado(clave_orden, estado)

    def revisar(self) -> tuple[int, int]:
        return self._s.revisar()

    def reportes(self) -> dict[str, str]:
        return {
            "Conteo por estado": str(self._s.conteo_por_estado()),
            "Ingresos por tipo": str(self._s.ingresos_por_tipo()),
            "Top estudios": str(self._s.top_estudios()),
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
