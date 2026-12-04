"""E02. Contrato raíz del dominio Laboratorio de análisis clínicos.

Abstracción (Booch): define QUÉ se puede pedir a todo objeto cotizable,
sin decir CÓMO. Referencias: jerarquia06.py (ABC y @abstractmethod),
construccion09.py (@classmethod y @staticmethod), construccion01.py
(atributos de clase).
"""

from abc import ABC, abstractmethod
from typing import ClassVar


class Tarifable(ABC):
    """Contrato raíz: todo lo que puede cotizarse por un número de días."""

    MONEDA: ClassVar[str] = "MXN"
    IVA: ClassVar[float] = 0.16

    def cotizar(self, dias: int) -> float:
        """Método plantilla: valida ``dias`` y delega en ``_calcular``.

        Raises:
            ValueError: si ``dias`` es menor que 1.
        """
        # TODO E02: implementar `Tarifable.cotizar`

        # Validar que el número de días sea por lo menos 1.
        if dias < 1:
            raise ValueError(
            "El número de días debe de ser mayor o igual a 1."
        )
        # Delegar el cálculo específico al método abstracto implementado por los subtipos.
        return self._calcular(dias)
        #raise NotImplementedError

    def cotizar_con_iva(self, dias: int) -> float:
        """Cotización con IVA, redondeada a dos decimales."""
        # TODO E02: implementar `Tarifable.cotizar_con_iva`
        #Obtener primero la cotización sin IVA
        subtotal = self.cotizar(dias)
        #Calcular el IVA utilizando el poretnaj declarado
        total_con_iva = subtotal * (1 + self.IVA)
        #Redondear el resultado a dos decimales
        return self.redondear(total_con_iva)
        #raise NotImplementedError

    @abstractmethod
    def _calcular(self, dias: int) -> float:
        """Paso variable del método plantilla (lo define cada subtipo)."""

    @staticmethod
    def redondear(valor: float) -> float:
        """Redondea a dos decimales (no depende de la instancia)."""
        # TODO E02: implementar `Tarifable.redondear`

        #Aplicar el redondeo estandar a dos decimales
        return round(valor, 2)

        #raise NotImplementedError

    @classmethod
    def moneda(cls) -> str:
        """Devuelve la moneda declarada en la clase (construccion09bis.py)."""
        # TODO E02: implementar `Tarifable.moneda`
        #retorna el atributo de la clase MONEDA utilizando cls
        return cls.MONEDA
        #raise NotImplementedError
