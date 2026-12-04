"""E06. Actor del dominio y jerarquía de niveles.

Referencias: construccion08.py (Singleton con ``__new__``), jerarquia07.py
(polimorfismo sobre una ABC), construccion09.py (constructor alternativo con
@classmethod), persona04.py (privado + propiedad de solo lectura).
"""

from abc import ABC, abstractmethod
from typing import ClassVar

from .clave import Clave


class Nivel(ABC):
    """Nivel del paciente; cada subclase es un Singleton con su descuento."""

    NOMBRE: ClassVar[str] = ""
    _instancia: ClassVar["Nivel | None"] = None

    def __new__(cls) -> "Nivel":
        """Devuelve siempre la misma instancia por subclase."""
        # TODO E06: implementar `Nivel.__new__`
        # Implementar el patrón Singleton.
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia

    @abstractmethod
    def descuento(self) -> float:
        """Fracción de descuento (0.0 a 1.0)."""

    @staticmethod
    def desde_nombre(nombre: str) -> "Nivel":
        """Fábrica de niveles BASICO, PLATA y ORO."""
        # TODO E06: implementar `Nivel.desde_nombre`
        # Mapear el nombre a su instancia correspondiente.
        match nombre.strip().upper():
            case "BASICO":
                return Basico()
            case "PLATA":
                return Plata()
            case "ORO":
                return Oro()
            case _:
                raise ValueError(f"Nivel desconocido: '{nombre}'.")

    def __str__(self) -> str:
        return self.NOMBRE


class Basico(Nivel):
    """Sin descuento."""

    NOMBRE = "BASICO"
    _instancia = None

    def descuento(self) -> float:
        # TODO E06: implementar `Basico.descuento`
        # Retornar 0 % de descuento.
        return 0.0


class Plata(Nivel):
    """Nivel intermedio."""

    NOMBRE = "PLATA"
    _instancia = None

    def descuento(self) -> float:
        # TODO E06: implementar `Plata.descuento`
        # Retornar 5 % de descuento.
        return 0.05


class Oro(Nivel):
    """Nivel superior."""

    NOMBRE = "ORO"
    _instancia = None

    def descuento(self) -> float:
        # TODO E06: implementar `Oro.descuento`
        # Retornar 10 % de descuento.
        return 0.10


class Paciente:
    """Actor del dominio: persona que solicita estudios."""

    PREFIJO: ClassVar[str] = "PAC"

    def __init__(
            self, nombre: str, correo: str, nivel: Nivel | None = None,
            clave: str | None = None
    ) -> None:
        """Nivel por omisión: ``Basico()``."""
        # TODO E06: implementar `Paciente.__init__`
        # Inicializar los atributos privados.
        self._nombre = ""
        self._correo = ""
        self._nivel = Basico()

        # Asignar valores mediante propiedades para aplicar validaciones.
        self.nombre = nombre
        self.correo = correo

        # Asignar el nivel si fue proporcionado.
        if nivel is not None:
            self.nivel = nivel

        # Validar y registrar la clave proporcionada.
        if clave is not None:
            if not Clave.es_valida(clave):
                raise ValueError(f"La clave '{clave}' no es válida.")
            Clave.registrar(clave)
            self._clave = clave
        else:
            # Generar automáticamente la clave del paciente.
            self._clave = Clave.siguiente(self.PREFIJO)

    @classmethod
    def desde_texto(cls, texto: str) -> "Paciente":
        """Constructor alternativo: ``Nombre;correo;NIVEL``."""
        # TODO E06: implementar `Paciente.desde_texto`
        # Separar el texto por punto y coma.
        partes = [p.strip() for p in texto.split(";")]
        if len(partes) != 3:
            raise ValueError("El formato de texto debe ser 'Nombre;correo;NIVEL'.")
        nombre, correo, nombre_nivel = partes
        # Obtener la instancia correspondiente al nivel.
        nivel_obj = Nivel.desde_nombre(nombre_nivel)
        return cls(nombre=nombre, correo=correo, nivel=nivel_obj)

    @property
    def clave(self) -> str:
        # TODO E06: implementar `Paciente.clave`
        # Retornar la clave de solo lectura.
        return self._clave

    @property
    def nombre(self) -> str:
        # TODO E06: implementar `Paciente.nombre`
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        # TODO E06: implementar `Paciente.nombre`
        # Validar que el nombre no esté vacío.
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El nombre del paciente no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def correo(self) -> str:
        # TODO E06: implementar `Paciente.correo`
        return self._correo

    @correo.setter
    def correo(self, valor: str) -> None:
        # TODO E06: implementar `Paciente.correo`
        # Validar que el correo contenga @.
        if not isinstance(valor, str) or "@" not in valor.strip():
            raise ValueError("El correo electrónico no es válido.")
        # Eliminar espacios y convertir a minúsculas.
        self._correo = valor.strip().lower()

    @property
    def nivel(self) -> Nivel:
        # TODO E06: implementar `Paciente.nivel`
        return self._nivel

    @nivel.setter
    def nivel(self, valor: Nivel) -> None:
        # TODO E06: implementar `Paciente.nivel`
        # Validar que el valor sea una instancia de Nivel.
        if not isinstance(valor, Nivel):
            raise TypeError("El nivel debe ser una instancia de la clase Nivel.")
        self._nivel = valor

    def descuento(self) -> float:
        """Delegación en el nivel (polimorfismo)."""
        # TODO E06: implementar `Paciente.descuento`
        # Delegar el cálculo al nivel asociado.
        return self.nivel.descuento()

    def __str__(self) -> str:
        return f"{self.clave} {self.nombre} [{self.nivel}]"
