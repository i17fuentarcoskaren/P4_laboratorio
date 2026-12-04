"""E13. Conexión SQLite, esquema y transacciones como context manager."""
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager

DDL = """
      CREATE TABLE IF NOT EXISTS estudios (
                                              clave TEXT PRIMARY KEY CHECK (length(clave) = 8),
          tipo TEXT NOT NULL CHECK (tipo IN ('HEM', 'QUI', 'IMG')),
          nombre TEXT NOT NULL CHECK (length(trim(nombre)) > 0),
          precio_base REAL NOT NULL CHECK (precio_base > 0),
          atributo INTEGER NOT NULL
          );
      CREATE TABLE IF NOT EXISTS pacientes (
                                               clave TEXT PRIMARY KEY CHECK (length(clave) = 8),
          nombre TEXT NOT NULL,
          correo TEXT NOT NULL UNIQUE,
          nivel TEXT NOT NULL CHECK (nivel IN ('BASICO', 'PLATA', 'ORO'))
          );
      CREATE TABLE IF NOT EXISTS ordenes (
                                             clave TEXT PRIMARY KEY CHECK (length(clave) = 8),
          paciente TEXT NOT NULL REFERENCES pacientes(clave),
          fecha TEXT NOT NULL,
          estado TEXT NOT NULL CHECK (estado IN ('ABIERTA', 'EN_CURSO', 'CERRADA', 'CANCELADA')),
          alertada INTEGER NOT NULL DEFAULT 0 CHECK (alertada IN (0, 1))
          );
-- TODO E13: diseña la tabla lineas (composición) y justifícala en README (§7).
      CREATE TABLE IF NOT EXISTS lineas (
                                            orden TEXT NOT NULL REFERENCES ordenes(clave) ON DELETE CASCADE,
          posicion INTEGER NOT NULL CHECK (posicion >= 0),
          estudio TEXT NOT NULL REFERENCES estudios(clave),
          dias INTEGER NOT NULL CHECK (dias >= 1),
          PRIMARY KEY (orden, posicion)
          ); \
      """


def abrir(ruta: str) -> sqlite3.Connection:
    """Abre la base, activa llaves foráneas, configura row_factory y crea el esquema."""
    # TODO E13: implementar `abrir`
    # Permitir acceso desde el monitor; el servicio debe sincronizar las operaciones.
    con = sqlite3.connect(ruta, check_same_thread=False)
    con.execute("PRAGMA foreign_keys = ON")
    # Acceder a las filas por nombre de columna o posición.
    con.row_factory = sqlite3.Row
    con.executescript(DDL)
    return con


@contextmanager
def transaccion(con: sqlite3.Connection) -> Iterator[sqlite3.Connection]:
    """Unidad de trabajo: commit al salir bien, rollback ante excepción."""
    # TODO E13: implementar `transaccion`
    try:
        # Entregar la conexión al bloque with.
        yield con
    except Exception:
        # Deshacer los cambios y volver a lanzar la excepción.
        con.rollback()
        raise
    else:
        # Guardar los cambios realizados.
        con.commit()
