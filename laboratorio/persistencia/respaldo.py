"""E14. Respaldo complementario con ``pickle``.

Referencias: persistencia02.py y persistencia03.py. Investigación del
estudiante: ``__getstate__``/``__setstate__`` (necesarios porque un
``threading.Lock`` no es serializable).
"""

import pickle
from pathlib import Path

from ..modelo.transaccion import Orden


def respaldar(ruta: str | Path, ordenes: list[Orden]) -> int:
    """Serializa la lista completa; devuelve cuántas se guardaron."""
    # TODO E14: implementar `respaldar`
    #Convertir la ruta recibida a un objeto path
    ruta= Path(ruta)

    #Abrir el archivo en modo binario de escritura
    with ruta.open("wb") as archivo:
        #Serializar y guardar la lista completa de órdenes
        pickle.dump(ordenes, archivo)

    #Devolver la cantidad de órdenes respaldados
    return len(ordenes)
    #raise NotImplementedError


def restaurar(ruta: str | Path) -> list[Orden]:
    """Lee un respaldo previo.

    Raises:
        TypeError: si el contenido no es una lista de Orden.
    """
    # TODO E14: implementar `restaurar`
    #Convertir la ruta recibida a un objeto Path
    ruta= Path(ruta)

    #Abrir el archivo en modo binario de lectura
    with ruta.open("rb") as archivo:
        #Recuperar el objeto que fue almacenado con pickle
        contenido = pickle.load(archivo)

    #Verificar que el contenido principal sea una lista
    if not isinstance(contenido, list):
        raise TypeError(
            "El respaldo debe contener una lista de Orden.")

    #Verificar que todos los elementos de la lista sean Orden.
    if not all(isinstance(orden, Orden) for orden in contenido):
        raise TypeError(
            "El respaldo contiene elementos que no son instancias de Orden.")
    #Devolver las órdenes restauradas.
    return contenido


    #raise NotImplementedError
