"""E13. Repositorios SQLite con SQL explícito y mapeo de filas.

Referencias: jerarquia06.py (contrato abstracto), elemento.py
(reconstrucción polimórfica con ``Estudio.crear``).
"""

import sqlite3
from abc import ABC, abstractmethod
from datetime import date

from ..modelo.actor import Nivel, Paciente
from ..modelo.elemento import Estudio
from ..modelo.transaccion import Orden
from .conexion import transaccion


class Repositorio[T](ABC):
    """Contrato genérico de repositorio (la anotación ``[T]`` es sólo de tipos)."""

    def __init__(self, con: sqlite3.Connection) -> None:
        #Guardar la conexión SQLite para reutilizar en las operaciones
        self._con = con

    @abstractmethod
    def guardar(self, objeto: T) -> None:
        """Inserta o actualiza (upsert)."""

    @abstractmethod
    def obtener(self, clave: str) -> T | None:
        """Busca por clave."""

    @abstractmethod
    def todos(self) -> list[T]:
        """Recupera todos."""

    @abstractmethod
    def _mapear(self, fila: sqlite3.Row) -> T:
        """Convierte una fila en objeto."""


class RepositorioEstudio(Repositorio[Estudio]):
    """Persistencia de estudios (los tres subtipos en una tabla)."""
    #Denifir la consulta SQL: Insertar si la clave es una nueva o actualizar si ya existe
    _UPSERT = (
        "INSERT INTO estudios (clave, tipo, nombre, precio_base, atributo) "
        "VALUES (?, ?, ?, ?, ?) "
        "ON CONFLICT(clave) DO UPDATE SET nombre = excluded.nombre, "
        "precio_base = excluded.precio_base, atributo = excluded.atributo"
    )

    @staticmethod
    def _parametros(e: Estudio) -> tuple[str, str, str, float, int]:
        #Preparar los valores en el mismo orden qaue los signos ? de la consulta SQL
        return (e.clave, e.tipo, e.nombre, e.precio_base, e.valor_atributo())

    def guardar(self, objeto: Estudio) -> None:
        # TODO E13: implementar `RepositorioEstudio.guardar`

        #Insertar o actualizar dentro de una transacción
        with transaccion(self._con) as con:
            #Ejecutar la consulta con los datos del estudio, sin concatenar los valores al SQL
            con.execute(self._UPSERT, self._parametros(objeto))
        #raise NotImplementedError

    def guardar_varios(self, objetos: list[Estudio]) -> None:
        """Inserción masiva con ``executemany``."""
        # TODO E13: implementar `RepositorioEstudio.guardar_varios`
        #Abrir una unidad de trabajo: commit al terminar o rollback si ocurre un error
        with transaccion(self._con) as con:
            con.executemany(self._UPSERT, [self._parametros(e) for e in objetos])
        #raise NotImplementedError

    def eliminar(self, clave: str) -> None:
        """Eliminar por clave dentro de una transacción."""
        with transaccion(self._con) as con:
            cursor = con.execute("DELETE FROM estudios WHERE clave = ?", (clave,))
            if cursor.rowcount == 0:
                raise KeyError(clave)

    def obtener(self, clave: str) -> Estudio | None:
        # TODO E13: implementar `RepositorioEstudio.obtener`
        #Buscar por clave usando un parámetro SQL
        fila = self._con.execute("SELECT * FROM estudios WHERE clave = ?", (clave,)).fetchone()
        #Reconstruir el objeto si existe; de lo contrario devolver None
        return self._mapear(fila) if fila is not None else None
        #raise NotImplementedError

    def todos(self) -> list[Estudio]:
        #TODO E13: implementar `RepositorioEstudio.todos`
        # Recuperar filas en orden de inserción.
        #Recorrer ls filas en orden de insercion y convertir cada una en un objeto
        return [self._mapear(fila) for fila in self._con.execute("SELECT * FROM estudios ORDER BY rowid")]
        #raise NotImplementedError

    def _mapear(self, fila: sqlite3.Row) -> Estudio:
        """Reconstrucción polimórfica por la columna ``tipo``."""
        # TODO E13: implementar `RepositorioEstudio._mapear`
        #Usar la fábrica para reconstruir el subtipo correcto y conservar su clave original
        return Estudio.crear(fila['tipo'], fila['nombre'], fila['precio_base'], fila['atributo'], fila['clave'])
        #raise NotImplementedError


class RepositorioPaciente(Repositorio[Paciente]):
    """Persistencia de pacientes."""

    def guardar(self, objeto: Paciente) -> None:
        # TODO E13: implementar `RepositorioPaciente.guardar`
        #Abrir una unidad de trabajo
        with transaccion(self._con) as con:
            #Ejecutar el SQL con parametros para insertar o actualizar el registro
            con.execute(
                "INSERT INTO pacientes (clave, nombre, correo, nivel) VALUES (?, ?, ?, ?) "
                "ON CONFLICT(clave) DO UPDATE SET nombre=excluded.nombre, correo=excluded.correo, nivel=excluded.nivel",
                (objeto.clave, objeto.nombre, objeto.correo, objeto.nivel.NOMBRE),
            )
        #raise NotImplementedError

    def eliminar(self, clave: str) -> None:
        """Eliminar por clave dentro de una transacción."""
        with transaccion(self._con) as con:
            cursor = con.execute("DELETE FROM pacientes WHERE clave = ?", (clave,))
            if cursor.rowcount == 0:
                raise KeyError(clave)

    def obtener(self, clave: str) -> Paciente | None:
        # TODO E13: implementar `RepositorioPaciente.obtener`
        #Buscar por clave usando parametro SQL
        fila = self._con.execute("SELECT * FROM pacientes WHERE clave = ?", (clave,)).fetchone()
        #Reconstruir el objeto si existe; de lo contrario devolver None
        return self._mapear(fila) if fila is not None else None
        #raise NotImplementedError

    def todos(self) -> list[Paciente]:
        # TODO E13: implementar `RepositorioPaciente.todos`
        #Recorrer las filas en orden de inserción y convertir cada una en un objeto
        return [self._mapear(fila) for fila in self._con.execute("SELECT * FROM pacientes ORDER BY rowid")]
        #raise NotImplementedError

    def _mapear(self, fila: sqlite3.Row) -> Paciente:
        # TODO E13: implementar `RepositorioPaciente._mapear`
        #Reconstruir el nivlo mediante su fabrica
        return Paciente(fila['nombre'], fila['correo'], Nivel.desde_nombre(fila['nivel']), fila['clave'])
        #raise NotImplementedError


class RepositorioOrden(Repositorio[Orden]):
    """Persistencia de ordenes y sus líneas (composición)."""

    def __init__(
            self,
            con: sqlite3.Connection,
            repo_estudios: RepositorioEstudio,
            repo_pacientes: RepositorioPaciente,
    ) -> None:
        super().__init__(con)
        #Guardar el repositorio que permite recuperar los estudios de las líneas
        self._repo_estudios = repo_estudios
        #Guardar el repositorio que permite recuperar el paciente de cada orden
        self._repo_pacientes = repo_pacientes

    def guardar(self, objeto: Orden) -> None:
        """Upsert de la transacción y reemplazo de sus líneas en UNA transacción."""
        # TODO E13: implementar `RepositorioOrden.guardar`
        #Abrir una unidad de trabajo
        with transaccion(self._con) as con:
            # Ejecutar el SQL con parámetros para insertar o actualizar el registro.
            con.execute(
                "INSERT INTO ordenes (clave, paciente, fecha, estado, alertada) VALUES (?, ?, ?, ?, ?) "
                "ON CONFLICT(clave) DO UPDATE SET paciente=excluded.paciente, fecha=excluded.fecha, estado=excluded.estado, alertada=excluded.alertada",
                (objeto.clave, objeto.paciente.clave, objeto.fecha.isoformat(), objeto.estado, int(objeto.alertada)),
            )
            # Reemplazar las líneas sin duplicarlas, conservando su orden.
            # Eliminar las líneas anteriores de esta orden antes de guardar las actuales.
            con.execute("DELETE FROM lineas WHERE orden = ?", (objeto.clave,))
            # Insertar todas las líneas; enumerate asigna una posición a cada una.
            con.executemany(
                "INSERT INTO lineas (orden, posicion, estudio, dias) VALUES (?, ?, ?, ?)",
                [(objeto.clave, i, linea.estudio.clave, linea.dias) for i, linea in enumerate(objeto.lineas)],
            )
        #raise NotImplementedError

    def eliminar(self, clave: str) -> None:
        """Eliminar por clave dentro de una transacción."""
        with transaccion(self._con) as con:
            con.execute("DELETE FROM lineas WHERE orden = ?", (clave,))
            cursor = con.execute("DELETE FROM ordenes WHERE clave = ?", (clave,))
            if cursor.rowcount == 0:
                raise KeyError(clave)

    def obtener(self, clave: str) -> Orden | None:
        # TODO E13: implementar `RepositorioOrden.obtener`
        # Buscar por clave usando un parámetro SQL; fetchone devuelve una fila o None.
        fila = self._con.execute("SELECT * FROM ordenes WHERE clave = ?", (clave,)).fetchone()
        # Reconstruir el objeto si existe; de lo contrario devolver None.
        return self._mapear(fila) if fila is not None else None
        #raise NotImplementedError

    def todos(self) -> list[Orden]:
        # TODO E13: implementar `RepositorioOrden.todos`
        # Recorrer las filas en orden de inserción y convertir cada una en un objeto.
        return [self._mapear(fila) for fila in self._con.execute("SELECT * FROM ordenes ORDER BY rowid")]
        #raise NotImplementedError

    def _mapear(self, fila: sqlite3.Row) -> Orden:
        """Reconstruye la transacción, su paciente y sus líneas."""
        # TODO E13: implementar `RepositorioOrden._mapear`
        # Recuperar el paciente asociado mediante su clave foránea.
        paciente = self._repo_pacientes.obtener(fila['paciente'])
        # Comprobar que la referencia al paciente exista.
        if paciente is None:
            raise KeyError(fila['paciente'])
        # Reconstruir la orden con su clave, estado y alerta; convertir la fecha ISO a date.
        orden = Orden(paciente, date.fromisoformat(fila['fecha']), clave=fila['clave'], estado=fila['estado'], alertada=bool(fila['alertada']))
        # Reconstruir líneas existentes incluso si la orden ya está cerrada.
        # No usar agregar(), que sólo permite órdenes abiertas.
        # Consultar las líneas de esta orden respetando su posición original.
        for datos in self._con.execute("SELECT * FROM lineas WHERE orden = ? ORDER BY posicion", (orden.clave,)):
            # Recuperar el estudio asociado a la línea mediante su clave.
            estudio = self._repo_estudios.obtener(datos['estudio'])
            # Detectar una referencia a un estudio inexistente.
            if estudio is None:
                raise KeyError(datos['estudio'])
            # Reconstruir la línea con su orden contenedora y sus días, sin cambiar el estado.
            orden._lineas.append(Orden.Linea(orden, estudio, datos['dias']))
        # Devolver la orden completa con todas sus líneas.
        return orden

        #raise NotImplementedError
