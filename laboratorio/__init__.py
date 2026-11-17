"""Laboratorio de análisis clínicos — miniproyecto de Tecnologías de Programación (TecNM, IT Orizaba).

Paquetes: modelo, funcional, eventos, concurrencia, persistencia, servicio, app, ui.
Dependencias permitidas: ui → app → servicio → {modelo, funcional, eventos,
concurrencia, persistencia}; persistencia → modelo; modelo no depende de nadie.
"""

PROYECTO = "Laboratorio de análisis clínicos"


def info() -> dict[str, str]:
    """Metadatos del proyecto mostrados por la UI y el README.
    Returns:
        dict[str, str]: Diccionario que contiene las llaves clave con la
        información general y metadatos del miniproyecto."""

    #implementación de los datos institucionales y del proyecto
    return {
        "proyecto": PROYECTO,
        "descripcion": "miniproyecto de Tecnologías de Programación",
        "institución": "TecNM, IT Orizaba"
    }
    # TODO E01: implementar `info`
    raise NotImplementedError
