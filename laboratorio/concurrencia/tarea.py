"""E12. Tarea periódica con detención cooperativa.

Referencias: thread07.py (subclase de ``threading.Thread`` con ``run``),
thread04.py (``threading.Event``), thread01.py (``join``).
"""

import threading
from abc import ABC, abstractmethod


class TareaPeriodica(threading.Thread, ABC):
    """Hilo que ejecuta ``ejecutar()`` cada ``periodo`` segundos hasta ``detener()``."""

    def __init__(self, periodo: float, nombre: str = "tarea") -> None:
        # TODO E12: implementar `TareaPeriodica.__init__`
        # Validar periodo, inicializar Thread con daemon y crear evento de detención.
        if periodo <= 0:
            raise ValueError("El periodo debe ser mayor que 0 segundos.")

        # Inicializar la clase Thread.
        super().__init__(name=nombre, daemon=True)
        # Guardar el periodo como número decimal.
        self._periodo = float(periodo)
        # Inicialmente el evento está apagado.
        self._detener_evento = threading.Event()
        # Contador de ejecuciones de la tarea periódica.
        self.ejecuciones: int = 0
        # raise NotImplementedError

    def run(self) -> None:
        """Ciclo: mientras el evento no esté activo, ejecutar y esperar."""
        # TODO E12: implementar `TareaPeriodica.run`
        # Ejecutar trabajo y esperar de forma interrumpible.

        # Repetir mientras no se haya solicitado la detención.
        while not self._detener_evento.is_set():
            # Ejecutar el trabajo correspondiente a una iteración de la tarea.
            self.ejecutar()
            # Incrementar el contador después de cada ejecución.
            self.ejecuciones += 1

            # Esperar el tiempo indicado por _periodo.
            if self._detener_evento.wait(self._periodo):
                # Si wait() devuelve True, el evento fue activado.
                break
        # raise NotImplementedError

    def detener(self, espera: float = 2.0) -> None:
        """Detención cooperativa: activa el evento y espera con ``join``."""
        # TODO E12: implementar `TareaPeriodica.detener`
        # Señalar el evento de detención y esperar a que termine el hilo.
        self._detener_evento.set()
        # Comprobar que el hilo esté ejecutándose y que no intente detenerse a sí mismo mediante join.
        if self.is_alive() and threading.current_thread() is not self:
            # Esperar a que el hilo termine.
            # timeout evita esperar indefinidamente.
            self.join(timeout=espera)
        # raise NotImplementedError

    @abstractmethod
    def ejecutar(self) -> None:
        """Trabajo de cada ciclo."""