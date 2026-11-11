"""E04–E05. Clase base abstracta, capacidades (mixins) y subtipos.

Referencias: jerarquia05.py (especialización), jerarquia06.py (ABC),
jerarquia11.py y jerarquia12.py (herencia múltiple y colisión de métodos),
encapsulacion03.py (propiedad calculada), persona03.py (name mangling),
p10_match.py (``match``).
"""

from abc import abstractmethod
from typing import ClassVar

from .clave import Clave
from .contrato import Tarifable


class Estudio(Tarifable):
    """Abstracción central: estudio de laboratorio."""

    PREFIJO: ClassVar[str] = ""

    def __init__(self, nombre: str, precio_base: float, clave: str | None = None) -> None:
        """Inicializa nombre, precio base y clave (se genera si es ``None``)."""
        # TODO E04: implementar `Estudio.__init__`
        raise NotImplementedError

    @property
    def clave(self) -> str:
        """Identidad inmutable (solo lectura)."""
        # TODO E04: implementar `Estudio.clave`
        raise NotImplementedError

    @property
    def nombre(self) -> str:
        """Nombre descriptivo, no vacío."""
        # TODO E04: implementar `Estudio.nombre`
        raise NotImplementedError

    @nombre.setter
    def nombre(self, valor: str) -> None:
        # TODO E04: implementar `Estudio.nombre`
        raise NotImplementedError

    @property
    def precio_base(self) -> float:
        """Precio base por día, estrictamente positivo."""
        # TODO E04: implementar `Estudio.precio_base`
        raise NotImplementedError

    @precio_base.setter
    def precio_base(self, valor: float) -> None:
        # TODO E04: implementar `Estudio.precio_base`
        raise NotImplementedError

    @property
    def tipo(self) -> str:
        """Prefijo del subtipo (propiedad calculada)."""
        return self.PREFIJO

    def recargo(self) -> float:
        """Recargo por capacidades; la base no tiene ninguno."""
        return 0.0

    @abstractmethod
    def factor(self) -> float:
        """Factor multiplicativo propio del subtipo."""

    @abstractmethod
    def valor_atributo(self) -> int:
        """Valor del atributo distintivo del subtipo (para persistencia)."""

    def _calcular(self, dias: int) -> float:
        """Tarifa del subtipo por ``dias`` (fórmula: §6 del DOCX, por deducir)."""
        # TODO E04: implementar `Estudio._calcular`
        raise NotImplementedError

    def copiar(self) -> "Estudio":
        """Crea un objeto equivalente con clave NUEVA (identidad distinta)."""
        # TODO E05: implementar `Estudio.copiar`
        raise NotImplementedError

    @staticmethod
    def crear(
        prefijo: str, nombre: str, precio_base: float, valor: int, clave: str | None = None
    ) -> "Estudio":
        """Fábrica polimórfica: reconstruye el subtipo correcto según el prefijo.

        Raises:
            ValueError: si el prefijo no corresponde a ningún subtipo.
        """
        # TODO E05: implementar `Estudio.crear`
        raise NotImplementedError

    def __str__(self) -> str:
        return f"{self.clave} {self.nombre} (${self.precio_base:.2f}/día)"


class Capacidad:
    """Raíz de las capacidades: termina la cadena cooperativa de ``super()``."""

    def recargo(self) -> float:
        """Recargo neutro."""
        return 0.0

    def etiquetas(self) -> list[str]:
        """Etiquetas acumuladas por la cadena de ``super()``."""
        return []


class Urgente(Capacidad):
    """Capacidad: procesamiento prioritario."""

    RECARGO: ClassVar[float]  # TODO E05: valor por deducir de los ejemplos (§6)

    def recargo(self) -> float:
        # TODO E05: implementar `Urgente.recargo`
        raise NotImplementedError

    def etiquetas(self) -> list[str]:
        # TODO E05: implementar `Urgente.etiquetas`
        raise NotImplementedError


class Domiciliario(Capacidad):
    """Capacidad: toma de muestra a domicilio."""

    RECARGO: ClassVar[float]  # TODO E05: valor por deducir de los ejemplos (§6)

    def recargo(self) -> float:
        # TODO E05: implementar `Domiciliario.recargo`
        raise NotImplementedError

    def etiquetas(self) -> list[str]:
        # TODO E05: implementar `Domiciliario.etiquetas`
        raise NotImplementedError


class Hematologia(Estudio):
    """Biometría y afines. Atributo ``parametros`` (parámetros) entre 5 y 40."""

    # TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    PREFIJO: ClassVar[str] = "HEM"
    MINIMO: ClassVar[int] = 5
    MAXIMO: ClassVar[int] = 40
    ESCALA: ClassVar[int]  # TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(self, nombre: str, precio_base: float, parametros: int, clave: str | None = None) -> None:
        # TODO E05: implementar `Hematologia.__init__`
        raise NotImplementedError

    @property
    def parametros(self) -> int:
        """parámetros."""
        # TODO E05: implementar `Hematologia.parametros`
        raise NotImplementedError

    @parametros.setter
    def parametros(self, valor: int) -> None:
        # TODO E05: implementar `Hematologia.parametros`
        raise NotImplementedError

    def factor(self) -> float:
        """Factor propio del subtipo; depende de ``parametros`` y de ``ESCALA``."""
        # TODO E05: implementar `Hematologia.factor`
        raise NotImplementedError

    def valor_atributo(self) -> int:
        # TODO E05: implementar `Hematologia.valor_atributo`
        raise NotImplementedError


class Quimica(Estudio):
    """Química sanguínea. Atributo ``analitos`` (analitos) entre 1 y 30."""

    # TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    PREFIJO: ClassVar[str] = "QUI"
    MINIMO: ClassVar[int] = 1
    MAXIMO: ClassVar[int] = 30
    ESCALA: ClassVar[int]  # TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(self, nombre: str, precio_base: float, analitos: int, clave: str | None = None) -> None:
        # TODO E05: implementar `Quimica.__init__`
        raise NotImplementedError

    @property
    def analitos(self) -> int:
        """analitos."""
        # TODO E05: implementar `Quimica.analitos`
        raise NotImplementedError

    @analitos.setter
    def analitos(self, valor: int) -> None:
        # TODO E05: implementar `Quimica.analitos`
        raise NotImplementedError

    def factor(self) -> float:
        """Factor propio del subtipo; depende de ``analitos`` y de ``ESCALA``."""
        # TODO E05: implementar `Quimica.factor`
        raise NotImplementedError

    def valor_atributo(self) -> int:
        # TODO E05: implementar `Quimica.valor_atributo`
        raise NotImplementedError


class Imagen(Estudio):
    """Estudio de imagen. Atributo ``cortes`` (cortes) entre 1 y 200."""

    # TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    PREFIJO: ClassVar[str] = "IMG"
    MINIMO: ClassVar[int] = 1
    MAXIMO: ClassVar[int] = 200
    ESCALA: ClassVar[int]  # TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(self, nombre: str, precio_base: float, cortes: int, clave: str | None = None) -> None:
        # TODO E05: implementar `Imagen.__init__`
        raise NotImplementedError

    @property
    def cortes(self) -> int:
        """cortes."""
        # TODO E05: implementar `Imagen.cortes`
        raise NotImplementedError

    @cortes.setter
    def cortes(self, valor: int) -> None:
        # TODO E05: implementar `Imagen.cortes`
        raise NotImplementedError

    def factor(self) -> float:
        """Factor propio del subtipo; depende de ``cortes`` y de ``ESCALA``."""
        # TODO E05: implementar `Imagen.factor`
        raise NotImplementedError

    def valor_atributo(self) -> int:
        # TODO E05: implementar `Imagen.valor_atributo`
        raise NotImplementedError

    def recargo(self) -> float:
        """Colisión: ambas capacidades definen recargo(); resuélvela de forma explícita (regla: §6)."""
        # TODO E05: implementar `Imagen.recargo`
        raise NotImplementedError
