"""E07–E08 y E14. Transacción con estados, composición de líneas y totales.

Referencias: demo.py y jerarquia13.py (clase anidada), construccion13.py
(la parte la crea el todo), thread07.py (sección crítica), persistencia03.py
(pickle de objetos).
"""

import threading
from datetime import date
from typing import ClassVar

from .actor import Paciente
from .clave import Clave
from .contrato import Tarifable
from .elemento import Estudio


class Orden:
    """Transacción del dominio: orden de estudios."""

    PREFIJO: ClassVar[str] = "ORD"
    ABIERTA: ClassVar[str] = "ABIERTA"
    EN_CURSO: ClassVar[str] = "EN_CURSO"
    CERRADA: ClassVar[str] = "CERRADA"
    CANCELADA: ClassVar[str] = "CANCELADA"
    # TODO E07: traducir el diagrama de estados (§6) a una tabla de transiciones
    #tabla de transacciones de estado permitidas

    TRANSICIONES: ClassVar[dict[str, tuple[str, ...]]] = {
        ABIERTA: (EN_CURSO, CANCELADA),
        EN_CURSO: (CERRADA, CANCELADA),
        CERRADA: (),
        CANCELADA: (),
    }


    class Linea:
        """Parte de la composición: sólo existe dentro de su transacción."""

        def __init__(self, contenedora: "Orden", estudio: Estudio, dias: int) -> None:
            # TODO E07: implementar `Orden.Linea.__init__`
            #Validar días y almacenar referencias de la linea
            if not isinstance(estudio, Estudio):
                raise TypeError("estudio debe ser una instancia de Estudio.")
            if not isinstance(dias, int) or dias < 1:
                raise ValueError("dias debe ser un entero mayor o igual a 1.")
            self._contenedora = contenedora
            self._estudio = estudio
            self._dias = dias

            #raise NotImplementedError

        @property
        def contenedora(self) -> "Orden":
            """Referencia explícita al todo."""
            # TODO E07: implementar `Orden.Linea.contenedora`
            #retonar la orden contenedora
            return self._contenedora
            #raise NotImplementedError

        @property
        def estudio(self) -> Estudio:
            # TODO E07: implementar `Orden.Linea.estudio`
            #retornar el estudio asociado
            return self._estudio
            #raise NotImplementedError

        @property
        def dias(self) -> int:
            # TODO E07: implementar `Orden.Linea.dias`
            return self._dias
            #raise NotImplementedError

        def importe(self) -> float:
            """Importe de la línea = cotización polimórfica del estudio."""
            # TODO E08: implementar `Orden.Linea.importe`
            #cotizar el estudio por el numero de dias de la linea
            return self._estudio.cotizar(self._dias)
            #raise NotImplementedError

    def __init__(
            self,
            paciente: Paciente,
            fecha: date,
            clave: str | None = None,
            estado: str = "ABIERTA",
            alertada: bool = False,
    ) -> None:
        # TODO E07: implementar `Orden.__init__`
        #inicializar atributos, candado, clave, paciente, fecha, estado y lineas

        #validar paciente
        if not isinstance(paciente, Paciente):
            raise TypeError("paciente debe ser una instancia de Paciente.")
        #validar fecha
        if not isinstance(fecha, date):
            raise TypeError("fecha debe ser una instancia de date.")
        #validar estado inicial
        if estado not in self.TRANSICIONES:
            raise ValueError(f"Estado inicial no válido: '{estado}'.")

        #inicializar atributos
        self._candado = threading.Lock()
        self._paciente = paciente
        self._fecha = fecha
        self._estado = estado
        #lista donde se almacenaran las lineas de la orden
        self._lineas : list[Orden.Linea] = []
        #indica si la orden ya fue alertada
        self.alertada = alertada

        #generar una clave automaticamente o utilizar una clave proporcionada
        if clave is not None:
            #validar clave proporcionada
            if not Clave.es_valida(clave):
                raise ValueError(f"La clave '{clave}' no es válida.")
            #Registrar la clave
            Clave.registrar(clave)
            #guarda la clave
            self._clave = clave
        #Generar una nueva clave automatica
        else:
            self._clave = Clave.siguiente(self.PREFIJO)

        #raise NotImplementedError

    @property
    def clave(self) -> str:
        # TODO E07: implementar `Orden.clave`
        #Retornar clave de la orden
        return self._clave
        #raise NotImplementedError

    @property
    def paciente(self) -> Paciente:
        # TODO E07: implementar `Orden.paciente`
        #Retonar paciente de la orden
        return self._paciente
        #raise NotImplementedError

    @property
    def fecha(self) -> date:
        # TODO E07: implementar `Orden.fecha`
        #Retonar fecha de apertura
        return self._fecha
        #raise NotImplementedError

    @property
    def estado(self) -> str:
        # TODO E07: implementar `Orden.estado`
        #retornar estado actual
        return self._estado
        #raise NotImplementedError

    @property
    def lineas(self) -> tuple["Orden.Linea", ...]:
        """Vista inmutable de las líneas."""
        # TODO E07: implementar `Orden.lineas`
        #Devolver copia en tupla para proteger la coleccion interna.
        with self._candado:
            return tuple(self._lineas)
        #raise NotImplementedError

    def agregar(self, estudio: Estudio, dias: int) -> "Orden.Linea":
        """Crea y posee una línea; sólo en estado ABIERTA. Sección crítica."""
        # TODO E07: implementar `Orden.agregar`
        #seccion critica protegida con _candado
        with self._candado:
            #solo se pueden agregar lineas cuando la orden esta ABIERTA
            if self._estado != self.ABIERTA:
                raise ValueError(f"No se pueden agregar líneas en estado '{self._estado}'.")
            #crear una nueva linea
            linea = self.Linea(self, estudio, dias)
            #Agregar la linea a la lista
            self._lineas.append(linea)
            #retonar la linea creada
            return linea
            #raise NotImplementedError

    def _restaurar_linea(self, estudio: Estudio, dias: int) -> None:
        """Uso exclusivo de persistencia: agrega sin validar el estado."""
        # TODO E07: implementar `Orden._restaurar_linea`
        #Agregar linea directamente durante reconstruccion desde persistencia
        with self._candado:
            #crear la linea
            linea = self.Linea(self, estudio, dias)
            #Agregarla a la colección
            self._lineas.append(linea)
        #raise NotImplementedError

    def cambiar_estado(self, nuevo: str) -> None:
        """Aplica una transición válida de TRANSICIONES.

        Raises:
            ValueError: transición no permitida o EN_CURSO sin líneas.
        """
        # TODO E07: implementar `Orden.cambiar_estado`
        #validar transición y regla de negocio para EN_CURSO
        with self._candado:
            #Obtener los estados permitidos para el estado actual
            permitidos= self.TRANSICIONES.get(self._estado, (),)
            #Verificar que la transicion sea válida
            if nuevo not in permitidos:
                raise ValueError(f"Transición no válida de '{self._estado}' a '{nuevo}'.")
            #Para pasar a EN_CURSO debe existir al menos una línea
            if nuevo == self.EN_CURSO and len(self._lineas) == 0:
                raise ValueError("No se puede pasar a EN_CURSO sin al menos una línea.")
            #Cambiar el estado
            self._estado = nuevo
        #raise NotImplementedError

    def antiguedad(self, hoy: date) -> int:
        """Días transcurridos desde la apertura."""
        # TODO E07: implementar `Orden.antiguedad`
        #Restar la fecha de apertura a la fecha actual y obtener la cantidad de dias
        return (hoy - self._fecha).days
        #raise NotImplementedError

    def subtotal(self) -> float:
        """Suma de importes de las líneas."""
        # TODO E08: implementar `Orden.subtotal`
        #sumar el importe de todas las lineas
        with self._candado:
            suma = sum(linea.importe() for linea in self._lineas)
            #Redondear el resultado
            return Tarifable.redondear(suma)
        #raise NotImplementedError

    def descuento(self) -> float:
        """Monto de descuento según el nivel del paciente."""
        # TODO E08: implementar `Orden.descuento`
        #Obtener subtotal
        subtotal = self.subtotal()
        #Calcular el monto del descuento
        porcentaje = self.paciente.descuento()
        monto_descuento = subtotal * porcentaje
        #Redondear el descuento
        return Tarifable.redondear(monto_descuento)
        #raise NotImplementedError

    def total(self) -> float:
        """Total = subtotal - descuento."""
        # TODO E08: implementar `Orden.total`
        #Calcular: total= subtotal - descuento
        return Tarifable.redondear(self.subtotal() - self.descuento())
        #raise NotImplementedError

    def __getstate__(self) -> dict[str, object]:
        """Excluye el candado (no serializable), equivalente a ``transient``."""
        # TODO E14: implementar `Orden.__getstate__`
        #Copiar el diccionario de atributos
        estado_dict = self.__dict__.copy()
        #El lock no se puede serializar con pickle, por eso se elimina antes de guardar
        estado_dict.pop("_candado", None)
        return estado_dict
        #raise NotImplementedError

    def __setstate__(self, estado: dict[str, object]) -> None:
        """Restaura atributos y crea un candado nuevo."""
        # TODO E14: implementar `Orden.__setstate__`
        #Restaurar los atributos originales
        self.__dict__.update(estado)
        #Crear un nuevo candado después de deserializar
        self._candado = threading.Lock()
        #raise NotImplementedError

    def __str__(self) -> str:
        # TODO E07: implementar `Orden.__str__`
        #Representación legible de la orden
        return (
            f"{self._clave} [{self._estado}] "
            f"({len(self._lineas)} líneas) - "
            f"Total: ${self.total():.2f}"
        )
        #raise NotImplementedError
