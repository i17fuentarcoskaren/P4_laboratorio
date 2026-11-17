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

    _UPSERT = (
        "INSERT INTO estudios (clave, tipo, nombre, precio_base, atributo) "
        "VALUES (?, ?, ?, ?, ?) "
        "ON CONFLICT(clave) DO UPDATE SET nombre = excluded.nombre, "
        "precio_base = excluded.precio_base, atributo = excluded.atributo"
    )

    @staticmethod
    def _parametros(e: Estudio) -> tuple[str, str, str, float, int]:
        return (e.clave, e.tipo, e.nombre, e.precio_base, e.valor_atributo())

    def guardar(self, objeto: Estudio) -> None:
        # TODO E13: implementar `RepositorioEstudio.guardar`
        raise NotImplementedError

    def guardar_varios(self, objetos: list[Estudio]) -> None:
        """Inserción masiva con ``executemany``."""
        # TODO E13: implementar `RepositorioEstudio.guardar_varios`
        raise NotImplementedError

    def obtener(self, clave: str) -> Estudio | None:
        # TODO E13: implementar `RepositorioEstudio.obtener`
        raise NotImplementedError

    def todos(self) -> list[Estudio]:
        # TODO E13: implementar `RepositorioEstudio.todos`
        raise NotImplementedError

    def _mapear(self, fila: sqlite3.Row) -> Estudio:
        """Reconstrucción polimórfica por la columna ``tipo``."""
        # TODO E13: implementar `RepositorioEstudio._mapear`
        raise NotImplementedError


class RepositorioPaciente(Repositorio[Paciente]):
    """Persistencia de pacientes."""

    def guardar(self, objeto: Paciente) -> None:
        # TODO E13: implementar `RepositorioPaciente.guardar`
        raise NotImplementedError

    def obtener(self, clave: str) -> Paciente | None:
        # TODO E13: implementar `RepositorioPaciente.obtener`
        raise NotImplementedError

    def todos(self) -> list[Paciente]:
        # TODO E13: implementar `RepositorioPaciente.todos`
        raise NotImplementedError

    def _mapear(self, fila: sqlite3.Row) -> Paciente:
        # TODO E13: implementar `RepositorioPaciente._mapear`
        raise NotImplementedError


class RepositorioOrden(Repositorio[Orden]):
    """Persistencia de ordenes y sus líneas (composición)."""

    def __init__(
        self,
        con: sqlite3.Connection,
        repo_estudios: RepositorioEstudio,
        repo_pacientes: RepositorioPaciente,
    ) -> None:
        super().__init__(con)
        self._repo_estudios = repo_estudios
        self._repo_pacientes = repo_pacientes

    def guardar(self, objeto: Orden) -> None:
        """Upsert de la transacción y reemplazo de sus líneas en UNA transacción."""
        # TODO E13: implementar `RepositorioOrden.guardar`
        raise NotImplementedError

    def obtener(self, clave: str) -> Orden | None:
        # TODO E13: implementar `RepositorioOrden.obtener`
        raise NotImplementedError

    def todos(self) -> list[Orden]:
        # TODO E13: implementar `RepositorioOrden.todos`
        raise NotImplementedError

    def _mapear(self, fila: sqlite3.Row) -> Orden:
        """Reconstruye la transacción, su paciente y sus líneas."""
        # TODO E13: implementar `RepositorioOrden._mapear`
        raise NotImplementedError
