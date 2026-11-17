"""E03. Identidad de los objetos: claves ``PPP-0000``.

Referencias: construccion03.py (contador como atributo de clase),
construccion09.py (@classmethod / @staticmethod), thread07.py (sincronización).
"""

import threading
from typing import ClassVar


class Clave:
    """Generador y validador de claves con prefijo de 3 letras y 4 dígitos."""

    _contadores: ClassVar[dict[str, int]] = {}
    _candado: ClassVar[threading.Lock] = threading.Lock()

    @staticmethod
    def es_valida(texto: str) -> bool:
        """``True`` si ``texto`` tiene la forma ``ABC-0001``."""
        #validar usando una expresión regular (3 letras mayuscu, glasuion, 4 digitos)
        patron = r"^[A-Z]{3}-\d{4}$"
        return bool(re.match(patron, texto))
        # TODO E03: implementar `Clave.es_valida`
        #raise NotImplementedError

    @classmethod
    def siguiente(cls, prefijo: str) -> str:
        """Devuelve la siguiente clave del prefijo; segura entre hilos.

        Raises:
            ValueError: si el prefijo no son 3 letras mayúsculas.
        """
        # TODO E03: implementar `Clave.siguiente`
        if not(isinstance(prefijo, str) and re.match(r"^[A-Z]{3}-\d{4}$", prefijo)):
            raise ValueError("El prefijo debe constar exactamente de 3 letras mayúsculas.")
        #raise NotImplementedError
        #Asegurar sincronización entre hilos al modificar el contador compatido
        with cls._candado:
            actual = cls._contadores.get(prefijo, 0) + 1
            cls._contadores[prefijo] = actual
            #formatear la clave con el prefijo y los 4 digitos rellenados con ceros a la izquierda
            return f"{prefijo}-{actual:04d}"
    @classmethod
    def registrar(cls, clave: str) -> None:
        """Informa una clave existente (p. ej. leída de SQLite) para no repetirla."""
        # TODO E03: implementar `Clave.registrar`
        #Validar la clave y actualizar el contador si el numero es mayor
        if not cls.es_valida(clave):
            raise ValueError(f"La clave '{clave}' no tiene un formato válido.")
        prefijo, numero_str = clave.split("-")
        numero = int(numero_str)
        with cls._candado:
            actual = cls._contadores.get(prefijo, 0)
            if numero > actual:
                cls._contadores[prefijo] = numero
        #raise NotImplementedError

    @classmethod
    def reiniciar(cls) -> None:
        """Reinicia todos los contadores (uso en pruebas)."""
        with cls._candado:
            cls._contadores.clear()
