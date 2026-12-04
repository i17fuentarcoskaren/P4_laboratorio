"""
E04–E05. Clase base abstracta, capacidades (mixins) y subtipos.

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

    def __init__(
            self,
            nombre: str,
            precio_base: float,
            clave: str | None = None
    ) -> None:
        """Inicializa nombre, precio base y clave (se genera si es ``None``)."""
        # Inicializar los atributos privados.
        self._nombre = ""
        self._precio_base = 0.0

        #Asignar los valores mediante las propiedades para aplicar sus respectivas validaciones.
        self.nombre = nombre
        self.precio_base = precio_base
        if clave is not None:
            # Validar el formato de la clave.
            if not Clave.es_valida(clave):
                raise ValueError(f"La clave '{clave}' no es válida.")

            # Validar el prefijo del estudio.
            if not clave.startswith(self.PREFIJO + "-"):
                raise ValueError(
                    f"La clave debe tener el prefijo '{self.PREFIJO}'."
                )
            #Registrar y asignar la clave
            Clave.registrar(clave)
            self._clave = clave
        else:
            #Generar automaticamente la clave del estudio
            self._clave = Clave.siguiente(self.PREFIJO)

    @property
    def clave(self) -> str:
        """Identidad inmutable (solo lectura)."""

        # TODO E04: implementar ``Estudio.clave``

        # Retornar la clave interna.
        return self._clave

        # raise NotImplementedError

    @property
    def nombre(self) -> str:
        """Nombre descriptivo, no vacío."""

        # TODO E04: implementar ``Estudio.nombre``

        return self._nombre

        # raise NotImplementedError

    @nombre.setter
    def nombre(self, valor: str) -> None:
        # TODO E04: implementar ``Estudio.nombre``

        # Validar que el nombre no esté vacío o compuesto por espacios.
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El nombre no puede estar vacío.")

        # Guardar el nombre sin espacios al inicio ni al final.
        self._nombre = valor.strip()

        # raise NotImplementedError

    @property
    def precio_base(self) -> float:
        """Precio base por día, estrictamente positivo."""

        return self._precio_base

        # TODO E04: implementar ``Estudio.precio_base``
        # raise NotImplementedError

    @precio_base.setter
    def precio_base(self, valor: float) -> None:
        # Validar que el precio base sea mayor a 0.
        if not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError(
                "El precio base debe ser estrictamente positivo."
            )

        self._precio_base = float(valor)

        # raise NotImplementedError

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
        """Tarifa del subtipo por ``dias``."""

        # Fórmula base de cálculo:
        # precio_base * dias * factor() * (1 + recargo())
        subtotal = self.precio_base * dias * self.factor()
        total_con_recargo = subtotal * (1.0 + self.recargo())

        return self.redondear(total_con_recargo)

        # TODO E04: implementar ``Estudio._calcular``
        # raise NotImplementedError

    def copiar(self) -> "Estudio":
        """Crea un objeto equivalente con clave NUEVA (identidad distinta)."""

        # TODO E05: implementar ``Estudio.copiar``

        # Instanciar una copia usando el valor del atributo y una nueva clave generada.
        return self.crear(
            prefijo=self.PREFIJO,
            nombre=self.nombre,
            precio_base=self.precio_base,
            valor=self.valor_atributo(),
            clave=None
        )

        #raise NotImplementedError

    @staticmethod
    def crear(
            prefijo: str,
            nombre: str,
            precio_base: float,
            valor: int,
            clave: str | None = None
    ) -> "Estudio":
        """Fábrica polimórfica: reconstruye el subtipo correcto según el prefijo.

        Raises:
            ValueError: si el prefijo no corresponde a ningún subtipo.
        """

        # TODO E05: implementar ``Estudio.crear``

        # Usar coincidencia de patrones (match-case) según el prefijo.
        match prefijo:
            case "HEM":
                return Hematologia(
                    nombre,
                    precio_base,
                    valor,
                    clave
                )

            case "QUI":
                return Quimica(
                    nombre,
                    precio_base,
                    valor,
                    clave
                )

            case "IMG":
                return Imagen(
                    nombre,
                    precio_base,
                    valor,
                    clave
                )

            case _:
                raise ValueError(
                    f"Prefijo de estudio desconocido: '{prefijo}'."
                )

        # raise NotImplementedError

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

    RECARGO: ClassVar[float] = 0.25
    # TODO E05: valor por deducir de los ejemplos (§6)

    def recargo(self) -> float:
        # TODO E05: implementar ``Urgente.recargo``

        # Sumar el recargo actual con el siguiente en la cadena MRO.
        return Urgente.RECARGO + super().recargo()

        # raise NotImplementedError

    def etiquetas(self) -> list[str]:
        # TODO E05: implementar ``Urgente.etiquetas``

        # Agregar la etiqueta descriptiva a la lista acumulada.
        return ["urgente"] + super().etiquetas()

        # raise NotImplementedError


class Domiciliario(Capacidad):
    """Capacidad: toma de muestra a domicilio."""

    RECARGO: ClassVar[float] = 0.10
    # TODO E05: valor por deducir de los ejemplos (§6)

    def recargo(self) -> float:
        # TODO E05: implementar ``Domiciliario.recargo``

        # Sumar el recargo actual con el siguiente en la cadena MRO.
        return Domiciliario.RECARGO + super().recargo()

        # raise NotImplementedError

    def etiquetas(self) -> list[str]:
        # TODO E05: implementar ``Domiciliario.etiquetas``

        # Agregar la etiqueta descriptiva a la lista acumulada.
        return ["domiciliario"] + super().etiquetas()

        # raise NotImplementedError


class Hematologia(Urgente, Estudio):
    """Biometría y afines. Atributo ``parametros`` entre 5 y 40."""

    # TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    PREFIJO: ClassVar[str] = "HEM"
    MINIMO: ClassVar[int] = 5
    MAXIMO: ClassVar[int] = 40


    ESCALA: ClassVar[float] = 0.025
    # TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(
            self,
            nombre: str,
            precio_base: float,
            parametros: int,
            clave: str | None = None
    ) -> None:
        # TODO E05: implementar ``Hematologia.__init__``

        super().__init__(nombre, precio_base, clave)

        self._parametros = 0
        self.parametros = parametros

        # raise NotImplementedError

    @property
    def parametros(self) -> int:
        """Parámetros."""

        # TODO E05: implementar ``Hematologia.parametros``

        # Retornar parámetros.
        return self._parametros

        # raise NotImplementedError

    @parametros.setter
    def parametros(self, valor: int) -> None:
        # TODO E05: implementar ``Hematologia.parametros``

        if not isinstance(valor, int) or not (
                self.MINIMO <= valor <= self.MAXIMO
        ):
            raise ValueError(
                f"Los parámetros deben estar entre "
                f"{self.MINIMO} y {self.MAXIMO}."
            )

        self._parametros = valor

        # raise NotImplementedError

    def factor(self) -> float:
        """Factor propio del subtipo; depende de ``parametros`` y de ``ESCALA``."""

        # TODO E05: implementar ``Hematologia.factor``

        # Calcular factor multiplicativo en la cantidad de parámetros.
        return 1.0 + (self.parametros * self.ESCALA)

        # raise NotImplementedError

    def valor_atributo(self) -> int:
        # TODO E05: implementar ``Hematologia.valor_atributo``

        return self.parametros

        # raise NotImplementedError


class Quimica(Domiciliario, Estudio):
    """Química sanguínea. Atributo ``analitos`` entre 1 y 30."""

    # TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    PREFIJO: ClassVar[str] = "QUI"
    MINIMO: ClassVar[int] = 1
    MAXIMO: ClassVar[int] = 30

    ESCALA: ClassVar[float] = 1 / 30
    # TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(
            self,
            nombre: str,
            precio_base: float,
            analitos: int,
            clave: str | None = None
    ) -> None:
        # TODO E05: implementar ``Quimica.__init__``

        super().__init__(nombre, precio_base, clave)

        self._analitos = 0
        self.analitos = analitos

        # raise NotImplementedError

    @property
    def analitos(self) -> int:
        """Analitos."""

        # TODO E05: implementar ``Quimica.analitos``

        # Retornar analitos.
        return self._analitos

        # raise NotImplementedError

    @analitos.setter
    def analitos(self, valor: int) -> None:
        # TODO E05: implementar ``Quimica.analitos``

        if not isinstance(valor, int) or not (
                self.MINIMO <= valor <= self.MAXIMO
        ):
            raise ValueError(
                f"Los analitos deben estar entre "
                f"{self.MINIMO} y {self.MAXIMO}."
            )

        self._analitos = valor

        # raise NotImplementedError

    def factor(self) -> float:
        """Factor propio del subtipo; depende de ``analitos`` y de ``ESCALA``."""

        # TODO E05: implementar ``Quimica.factor``

        # Calcular factor basado en analitos.
        return 1.0 + (self.analitos * self.ESCALA)

        # raise NotImplementedError

    def valor_atributo(self) -> int:
        # TODO E05: implementar ``Quimica.valor_atributo``

        return self.analitos

        # raise NotImplementedError


class Imagen(Urgente, Domiciliario, Estudio):
    """Estudio de imagen. Atributo ``cortes`` entre 1 y 200."""

    # TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    PREFIJO: ClassVar[str] = "IMG"
    MINIMO: ClassVar[int] = 1
    MAXIMO: ClassVar[int] = 200
    ESCALA: ClassVar[float] = 0.005
    # TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(
            self,
            nombre: str,
            precio_base: float,
            cortes: int,
            clave: str | None = None
    ) -> None:
        # TODO E05: implementar ``Imagen.__init__``

        super().__init__(nombre, precio_base, clave)

        self._cortes = 0
        self.cortes = cortes

        # raise NotImplementedError

    @property
    def cortes(self) -> int:
        """Cortes."""

        # TODO E05: implementar ``Imagen.cortes``

        # Retornar cortes.
        return self._cortes

        # raise NotImplementedError

    @cortes.setter
    def cortes(self, valor: int) -> None:
        # TODO E05: implementar ``Imagen.cortes``

        # Validar rango permitido.
        if not isinstance(valor, int) or not (
                self.MINIMO <= valor <= self.MAXIMO
        ):
            raise ValueError(
                f"Los cortes deben estar entre "
                f"{self.MINIMO} y {self.MAXIMO}."
            )

        self._cortes = valor

        # raise NotImplementedError

    def factor(self) -> float:
        """Factor propio del subtipo; depende de ``cortes`` y de ``ESCALA``."""

        # TODO E05: implementar ``Imagen.factor``

        # Calcular factor basado en cortes.
        return 1.0 + (self.cortes * self.ESCALA)

        # raise NotImplementedError

    def valor_atributo(self) -> int:
        # TODO E05: implementar ``Imagen.valor_atributo``

        return self.cortes

        # raise NotImplementedError

    def recargo(self) -> float:
        """Colisión: ambas capacidades definen recargo(); resuélvela de forma explícita (regla: §6)."""

        # TODO E05: implementar ``Imagen.recargo``

        # Resolver la herencia múltiple invocando explícitamente
        # a super().recargo() colaborativo.
        return super().recargo()

        # raise NotImplementedError
