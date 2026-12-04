"""E11. Programación funcional: reglas invocables y combinables.

Referencias: construccion15.py (objetos invocables con ``__call__``),
jerarquia10b.py (funciones como valores), uso de ``lambda`` en los ejemplos.
"""

from collections.abc import Callable, Iterable

from ..modelo.elemento import Estudio

Predicado = Callable[[Estudio], bool]


class Regla:
    """Predicado con nombre; se usa como función: ``regla(estudio)``."""

    def __init__(self, predicado: Predicado, nombre: str = "regla") -> None:
        #Guardar la función que contiene la condición de la regla
        self._predicado = predicado
        #Guardar un nombre descriptivo para identificar la regla
        self.nombre = nombre

    def __call__(self, estudio: Estudio) -> bool:
        """Evalúa la regla (construccion15.py)."""
        # TODO E11: implementar `Regla.__call__`
        #Ejecutar la función almacenada en _predicado
        #Pasando como argumento el estudio recibido
        return bool(self._predicado(estudio))
        #raise NotImplementedError

    def y(self, otra: "Regla") -> "Regla":
        """Conjunción: nueva regla con lambda que captura self y otra."""
        # TODO E11: implementar `Regla.y`
        #Crear una regla con AND logico
        return Regla(
            predicado=lambda e: self(e) and otra (e),
            nombre=f"({self.nombre} Y {otra.nombre})",
        )
        #raise NotImplementedError

    def o(self, otra: "Regla") -> "Regla":
        """Disyunción."""
        # TODO E11: implementar `Regla.o`
        #Crear una nueva regla que será True
        # self(e)     -> evalúa la primera regla.
        # otra(e)     -> evalúa la segunda regla.
        # or          -> basta con que una sea True.

        return Regla(
            predicado=lambda e: self(e) or otra(e),
            nombre=f"({self.nombre} O {otra.nombre})",)
        #raise NotImplementedError

    def negar(self) -> "Regla":
        """Negación."""
        # TODO E11: implementar `Regla.negar`
        #Invertir el resultado de evaluar self mediante lambda
        return Regla(
            predicado=lambda e: not self(e),
            nombre=f"(NO {self.nombre})",)
        raise NotImplementedError

    #Devolver el nombre de la regla
    def __str__(self) -> str:
        #Cuando la regla se convierta a texto, se mostrará su nombre
        return self.nombre


def precio_maximo(limite: float) -> Regla:
    """Fábrica de reglas: la lambda captura ``limite``."""
    # TODO E11: implementar `precio_maximo`
    #Validar el limite y devolver una regla cuyo predicado compare precio_base

    #Validar que el limite no sea negativo
    if limite < 0:
        raise ValueError("El limite de precio no puede ser negativo.")

    #Crear y devolver una regla
    #La lambda recibe un estudio y comprueba si su precio_base es menor o igual al limite
    return Regla(
        predicado=lambda e: e.precio_base <= limite,
        nombre=f"precio_max<={limite:.2f}", )
    #raise NotImplementedError


def de_tipo(prefijo: str) -> Regla:
    """Fábrica de reglas por prefijo de subtipo."""
    # TODO E11: implementar `de_tipo`

    #Eliminar espacios y convertir a mayusculas
    prefijo_normalizado = prefijo.strip().upper()

    #Devolver una regla que compare el tipo de estudio
    return Regla(
        predicado=lambda e: e.tipo.upper() == prefijo_normalizado,
        nombre=f"tipo=={prefijo_normalizado}",)
    #raise NotImplementedError


def filtrar(estudios: Iterable[Estudio], regla: Callable[[Estudio], bool]) -> list[Estudio]:
    """Función de orden superior: recibe la regla como argumento."""
    # TODO E11: implementar `filtrar`
    #Filtar los estudios que cumplan con la regla/predicado

    #Recorrer todos los estudios, solamente se agregan a la lista aquello para los cuales la regla devuelva True.

    return [
        estudio
        for estudio in estudios
        if regla(estudio)
    ]

    #raise NotImplementedError


def aplicar(estudios: Iterable[Estudio], funcion: Callable[[Estudio], float]) -> list[float]:
    """Función de orden superior: transforma cada estudio con ``funcion``."""
    # TODO E11: implementar `aplicar`
    #Aplicar la función de transformación a cada estudio
    return [
        funcion(estudio)
        for estudio in estudios
    ]
    #raise NotImplementedError
