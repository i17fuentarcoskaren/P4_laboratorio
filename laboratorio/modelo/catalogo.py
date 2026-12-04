"""E09–E10. Catálogo (agregación) y tipos anidados/locales.

Referencias: construccion05.py (``*args`` y ``**kwargs``), demo.py (el todo
referencia partes que existen por sí mismas), jerarquia13.py (clase anidada),
p10_match.py (``match``).
"""

from .elemento import Estudio


class CarteraEstudios:
    """Agregación de estudios: los contiene, pero no los crea ni los destruye."""

    def __init__(self, *estudios: Estudio) -> None:
        # TODO E09: implementar `CarteraEstudios.__init__`
        # Diccionario que conserva el orden de inserción.
        self._estudios: dict[str, Estudio] = {}
        if estudios:
            self.agregar(*estudios)

    def agregar(self, *estudios: Estudio) -> int:
        """Agrega uno o varios; rechaza claves repetidas. Devuelve cuántos agregó."""
        # TODO E09: implementar `CarteraEstudios.agregar`
        agregados = 0
        # Recorrer todos los estudios recibidos.
        for estudio in estudios:
            # CORRECCIÓN: validar que el objeto sea un Estudio.
            if not isinstance(estudio, Estudio):
                raise TypeError("El objeto debe ser una instancia de Estudio.")
            # Verificar que no exista otro estudio con la misma clave.
            if estudio.clave in self._estudios:
                raise ValueError(f"Ya existe un estudio con la clave '{estudio.clave}'.")
            # Agregar el estudio al diccionario e incrementar el contador.
            self._estudios[estudio.clave] = estudio
            agregados += 1
        # CORRECCIÓN: devolver el contador fuera del ciclo for.
        return agregados

    def obtener(self, clave: str) -> Estudio:
        """Raises: KeyError si no existe."""
        # TODO E09: implementar `CarteraEstudios.obtener`
        # Si la clave no existe, el diccionario genera KeyError.
        return self._estudios[clave]

    def quitar(self, clave: str) -> Estudio:
        # TODO E09: implementar `CarteraEstudios.quitar`
        # pop() elimina el estudio y lo devuelve.
        return self._estudios.pop(clave)

    def todos(self) -> tuple[Estudio, ...]:
        """Vista inmutable en orden de inserción."""
        # TODO E09: implementar `CarteraEstudios.todos`
        # Convertir los valores del diccionario en una tupla.
        return tuple(self._estudios.values())

    def __len__(self) -> int:
        # TODO E09: implementar `CarteraEstudios.__len__`
        # Retornar la cantidad de estudios.
        return len(self._estudios)

    def buscar(self, **criterios: object) -> list[Estudio]:
        """Filtra por ``tipo=``, ``texto=`` (en el nombre) y ``precio_max=``.

        Raises:
            ValueError: criterio desconocido.
        """
        # TODO E09: implementar `CarteraEstudios.buscar`
        # Validar los criterios de búsqueda.
        criterios_validos = {"tipo", "texto", "precio_max"}
        for clave_criterio in criterios:
            if clave_criterio not in criterios_validos:
                raise ValueError(f"Criterio de búsqueda desconocido: '{clave_criterio}'.")

        # Comenzar con todos los estudios.
        resultados = list(self._estudios.values())

        # FILTRO POR TIPO
        if "tipo" in criterios and criterios["tipo"] is not None:
            tipo_buscado = str(criterios["tipo"]).upper()
            resultados = [e for e in resultados if e.tipo.upper() == tipo_buscado]

        # FILTRO POR TEXTO
        if "texto" in criterios and criterios["texto"] is not None:
            texto_buscado = str(criterios["texto"]).lower()
            resultados = [e for e in resultados if texto_buscado in e.nombre.lower()]

        # FILTRO POR PRECIO MÁXIMO
        if "precio_max" in criterios and criterios["precio_max"] is not None:
            precio = criterios["precio_max"]
            # Verificar que el precio máximo sea numérico.
            if not isinstance(precio, (int, float)):
                raise ValueError("El criterio 'precio_max' debe ser numérico.")
            precio_tope = float(precio)
            resultados = [e for e in resultados if e.precio_base <= precio_tope]

        # Devolver la lista final de resultados.
        return resultados

    def ordenados(self, por: str = "nombre", descendente: bool = False) -> list[Estudio]:
        """Ordena por ``"nombre"``, ``"precio"`` o ``"clave"`` usando ``key=lambda``."""
        # TODO E09: implementar `CarteraEstudios.ordenados`
        # Seleccionar el criterio de ordenamiento con match.
        match por:
            case "nombre":
                return sorted(self._estudios.values(), key=lambda e: e.nombre.lower(), reverse=descendente)
            case "precio":
                return sorted(self._estudios.values(), key=lambda e: e.precio_base, reverse=descendente)
            case "clave":
                return sorted(self._estudios.values(), key=lambda e: e.clave, reverse=descendente)
            case _:
                raise ValueError(f"Criterio de ordenamiento no válido: '{por}'.")

    def resumen_por_tipo(self) -> dict[str, int]:
        """Cuenta estudios por tipo usando una CLASE LOCAL como acumulador."""

        class Acumulador:
            """Clase local: sólo existe dentro de este método."""

            def __init__(self) -> None:
                # Diccionario: tipo de estudio -> cantidad.
                self.cuentas: dict[str, int] = {}

            def sumar(self, tipo: str) -> None:
                self.cuentas[tipo] = self.cuentas.get(tipo, 0) + 1

        # TODO E10: implementar `CarteraEstudios.resumen_por_tipo`
        # Crear el acumulador y recorrer todos los estudios.
        acumulador = Acumulador()
        for estudio in self._estudios.values():
            acumulador.sumar(estudio.tipo)
        return acumulador.cuentas
