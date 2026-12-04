"""E03. Identidad de los objetos: claves ``PPP-0000``.

Referencias: construccion03.py (contador como atributo de clase),
construccion09.py (@classmethod / @staticmethod), thread07.py (sincronización).
"""
import re
import threading
from typing import ClassVar


class Clave:
    """Generador y validador de claves con prefijo de 3 letras y 4 dígitos."""

    _contadores: ClassVar[dict[str, int]] = {}
    _candado: ClassVar[threading.Lock] = threading.Lock()

    @staticmethod
    def es_valida(texto: str) -> bool:
        """``True`` si ``texto`` tiene la forma ``ABC-0001``."""
        # TODO E03: implementar `Clave.es_valida`
        #validar usando una expresión regular (3 letras mayusculas, guion, 4 digitos)
        patron = r"^[A-Z]{3}-\d{4}$"

        #re.match() comprueba si el texto cumple el patrón.
        #bool() convierte el resultado en True o False.
        return bool(re.match(patron, texto))

        #raise NotImplementedError

    @classmethod
    def siguiente(cls, prefijo: str) -> str:
        """Devuelve la siguiente clave del prefijo; segura entre hilos.

        Raises:
            ValueError: si el prefijo no son 3 letras mayúsculas.
        """
        # TODO E03: implementar `Clave.siguiente`
        #El prefijo debe contener únicamente 3 letras mayusculas
        if not (
                isinstance(prefijo, str)
                and re.match(r"^[A-Z]{3}$", prefijo)
        ):
            raise ValueError(
                "El prefijo debe constar exactamente de 3 letras mayúsculas."
            )
        #raise NotImplementedError

        # Asegurar sincronización entre hilos al modificar
        # el contador compartido.
        with cls._candado:

            #Obtener el contador actual del prefijo, si todavía no existe, comenzar desde cero.
            actual = cls._contadores.get(prefijo, 0) + 1

            # Guardar el nuevo valor del contador
            cls._contadores[prefijo] = actual

            # Formatear la clave con el prefijo y los 4 dígitos rellenados con ceros a la izquierda.
            return f"{prefijo}-{actual:04d}"

    @classmethod
    def registrar(cls, clave: str) -> None:
        """Informa una clave existente (p. ej. leída de SQLite) para no repetirla."""
        # TODO E03: implementar `Clave.registrar`

        #Validar que la clave tenga el formato correcto.
        if not cls.es_valida(clave):
            raise ValueError(
                f"La clave '{clave}' no tiene un formato válido."
            )

        #Separar el prefijo y el número.
        prefijo, numero_str = clave.split("-")

        #Convertir el número de texto a entero.
        numero = int(numero_str)

        #Proteger la modificación del contador compartido.
        with cls._candado:
            actual = cls._contadores.get(prefijo, 0)

            #Solo actualizar el contador si el número registrado es mayor al que actualmente conocemos.
            if numero > actual:
                cls._contadores[prefijo] = numero

        # raise NotImplementedError

    @classmethod
    def reiniciar(cls) -> None:
        """Reinicia todos los contadores (uso en pruebas)."""
        #Limpiar todos los contadores.
        with cls._candado:
            cls._contadores.clear()