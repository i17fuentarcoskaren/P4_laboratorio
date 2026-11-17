# TODO — Laboratorio de análisis clínicos

Total: **146** tareas en 16 grupos.

| Grupo | Tema | Tareas | Semana |
|---|---|---|---|
| E01 | Configuración del proyecto | 3 | 1 |
| E02 | Contrato raíz (abstracción) | 4 | 1 |
| E03 | Clave (identidad) | 3 | 1 |
| E04 | Clase base abstracta | 7 | 1 |
| E05 | Subtipos y capacidades (herencia múltiple) | 30 | 2 |
| E06 | Actor y niveles (Singleton) | 15 | 2 |
| E07 | Transacción, estados y composición | 16 | 2 |
| E08 | Totales | 4 | 2 |
| E09 | Catálogo (agregación) | 8 | 3 |
| E10 | Tipos anidados y locales | 1 | 3 |
| E11 | Programación funcional | 8 | 3 |
| E12 | Concurrencia y monitor | 8 | 3 |
| E13 | Persistencia SQLite | 15 | 4 |
| E14 | Respaldo pickle | 5 | 4 |
| E15 | Servicio y eventos | 15 | 4 |
| E16 | Reportes | 4 | 4 |

## Detalle

| Grupo | Archivo | Línea | Tarea |
|---|---|---|---|
| E01 | `laboratorio/__init__.py` | 13 | implementar `info` |
| E01 | `pyproject.toml` | 6 | escribe tu nombre y correo institucional |
| E01 | `pyproject.toml` | 11 | conserva sólo la tecnología de UI que elijas (tkinter viene con Python) |
| E02 | `laboratorio/modelo/contrato.py` | 25 | implementar `Tarifable.cotizar` |
| E02 | `laboratorio/modelo/contrato.py` | 30 | implementar `Tarifable.cotizar_con_iva` |
| E02 | `laboratorio/modelo/contrato.py` | 40 | implementar `Tarifable.redondear` |
| E02 | `laboratorio/modelo/contrato.py` | 46 | implementar `Tarifable.moneda` |
| E03 | `laboratorio/modelo/clave.py` | 20 | implementar `Clave.es_valida` |
| E03 | `laboratorio/modelo/clave.py` | 30 | implementar `Clave.siguiente` |
| E03 | `laboratorio/modelo/clave.py` | 36 | implementar `Clave.registrar` |
| E04 | `laboratorio/modelo/elemento.py` | 23 | implementar `Estudio.__init__` |
| E04 | `laboratorio/modelo/elemento.py` | 29 | implementar `Estudio.clave` |
| E04 | `laboratorio/modelo/elemento.py` | 35 | implementar `Estudio.nombre` |
| E04 | `laboratorio/modelo/elemento.py` | 40 | implementar `Estudio.nombre` |
| E04 | `laboratorio/modelo/elemento.py` | 46 | implementar `Estudio.precio_base` |
| E04 | `laboratorio/modelo/elemento.py` | 51 | implementar `Estudio.precio_base` |
| E04 | `laboratorio/modelo/elemento.py` | 73 | implementar `Estudio._calcular` |
| E05 | `laboratorio/modelo/elemento.py` | 78 | implementar `Estudio.copiar` |
| E05 | `laboratorio/modelo/elemento.py` | 90 | implementar `Estudio.crear` |
| E05 | `laboratorio/modelo/elemento.py` | 112 | valor por deducir de los ejemplos (§6) |
| E05 | `laboratorio/modelo/elemento.py` | 115 | implementar `Urgente.recargo` |
| E05 | `laboratorio/modelo/elemento.py` | 119 | implementar `Urgente.etiquetas` |
| E05 | `laboratorio/modelo/elemento.py` | 126 | valor por deducir de los ejemplos (§6) |
| E05 | `laboratorio/modelo/elemento.py` | 129 | implementar `Domiciliario.recargo` |
| E05 | `laboratorio/modelo/elemento.py` | 133 | implementar `Domiciliario.etiquetas` |
| E05 | `laboratorio/modelo/elemento.py` | 140 | declarar las capacidades que hereda y su orden (§6 y prueba 05) |
| E05 | `laboratorio/modelo/elemento.py` | 145 | valor por deducir de los ejemplos (§6) |
| E05 | `laboratorio/modelo/elemento.py` | 148 | implementar `Hematologia.__init__` |
| E05 | `laboratorio/modelo/elemento.py` | 154 | implementar `Hematologia.parametros` |
| E05 | `laboratorio/modelo/elemento.py` | 159 | implementar `Hematologia.parametros` |
| E05 | `laboratorio/modelo/elemento.py` | 164 | implementar `Hematologia.factor` |
| E05 | `laboratorio/modelo/elemento.py` | 168 | implementar `Hematologia.valor_atributo` |
| E05 | `laboratorio/modelo/elemento.py` | 175 | declarar las capacidades que hereda y su orden (§6 y prueba 05) |
| E05 | `laboratorio/modelo/elemento.py` | 180 | valor por deducir de los ejemplos (§6) |
| E05 | `laboratorio/modelo/elemento.py` | 183 | implementar `Quimica.__init__` |
| E05 | `laboratorio/modelo/elemento.py` | 189 | implementar `Quimica.analitos` |
| E05 | `laboratorio/modelo/elemento.py` | 194 | implementar `Quimica.analitos` |
| E05 | `laboratorio/modelo/elemento.py` | 199 | implementar `Quimica.factor` |
| E05 | `laboratorio/modelo/elemento.py` | 203 | implementar `Quimica.valor_atributo` |
| E05 | `laboratorio/modelo/elemento.py` | 210 | declarar las capacidades que hereda y su orden (§6 y prueba 05) |
| E05 | `laboratorio/modelo/elemento.py` | 215 | valor por deducir de los ejemplos (§6) |
| E05 | `laboratorio/modelo/elemento.py` | 218 | implementar `Imagen.__init__` |
| E05 | `laboratorio/modelo/elemento.py` | 224 | implementar `Imagen.cortes` |
| E05 | `laboratorio/modelo/elemento.py` | 229 | implementar `Imagen.cortes` |
| E05 | `laboratorio/modelo/elemento.py` | 234 | implementar `Imagen.factor` |
| E05 | `laboratorio/modelo/elemento.py` | 238 | implementar `Imagen.valor_atributo` |
| E05 | `laboratorio/modelo/elemento.py` | 243 | implementar `Imagen.recargo` |
| E06 | `laboratorio/modelo/actor.py` | 22 | implementar `Nivel.__new__` |
| E06 | `laboratorio/modelo/actor.py` | 32 | implementar `Nivel.desde_nombre` |
| E06 | `laboratorio/modelo/actor.py` | 46 | implementar `Basico.descuento` |
| E06 | `laboratorio/modelo/actor.py` | 57 | implementar `Plata.descuento` |
| E06 | `laboratorio/modelo/actor.py` | 68 | implementar `Oro.descuento` |
| E06 | `laboratorio/modelo/actor.py` | 81 | implementar `Paciente.__init__` |
| E06 | `laboratorio/modelo/actor.py` | 87 | implementar `Paciente.desde_texto` |
| E06 | `laboratorio/modelo/actor.py` | 92 | implementar `Paciente.clave` |
| E06 | `laboratorio/modelo/actor.py` | 97 | implementar `Paciente.nombre` |
| E06 | `laboratorio/modelo/actor.py` | 102 | implementar `Paciente.nombre` |
| E06 | `laboratorio/modelo/actor.py` | 107 | implementar `Paciente.correo` |
| E06 | `laboratorio/modelo/actor.py` | 112 | implementar `Paciente.correo` |
| E06 | `laboratorio/modelo/actor.py` | 117 | implementar `Paciente.nivel` |
| E06 | `laboratorio/modelo/actor.py` | 122 | implementar `Paciente.nivel` |
| E06 | `laboratorio/modelo/actor.py` | 127 | implementar `Paciente.descuento` |
| E07 | `laboratorio/modelo/transaccion.py` | 26 | traducir el diagrama de estados (§6) a una tabla de transiciones |
| E07 | `laboratorio/modelo/transaccion.py` | 33 | implementar `Orden.Linea.__init__` |
| E07 | `laboratorio/modelo/transaccion.py` | 39 | implementar `Orden.Linea.contenedora` |
| E07 | `laboratorio/modelo/transaccion.py` | 44 | implementar `Orden.Linea.estudio` |
| E07 | `laboratorio/modelo/transaccion.py` | 49 | implementar `Orden.Linea.dias` |
| E07 | `laboratorio/modelo/transaccion.py` | 65 | implementar `Orden.__init__` |
| E07 | `laboratorio/modelo/transaccion.py` | 70 | implementar `Orden.clave` |
| E07 | `laboratorio/modelo/transaccion.py` | 75 | implementar `Orden.paciente` |
| E07 | `laboratorio/modelo/transaccion.py` | 80 | implementar `Orden.fecha` |
| E07 | `laboratorio/modelo/transaccion.py` | 85 | implementar `Orden.estado` |
| E07 | `laboratorio/modelo/transaccion.py` | 91 | implementar `Orden.lineas` |
| E07 | `laboratorio/modelo/transaccion.py` | 96 | implementar `Orden.agregar` |
| E07 | `laboratorio/modelo/transaccion.py` | 101 | implementar `Orden._restaurar_linea` |
| E07 | `laboratorio/modelo/transaccion.py` | 110 | implementar `Orden.cambiar_estado` |
| E07 | `laboratorio/modelo/transaccion.py` | 115 | implementar `Orden.antiguedad` |
| E07 | `laboratorio/modelo/transaccion.py` | 144 | implementar `Orden.__str__` |
| E08 | `laboratorio/modelo/transaccion.py` | 54 | implementar `Orden.Linea.importe` |
| E08 | `laboratorio/modelo/transaccion.py` | 120 | implementar `Orden.subtotal` |
| E08 | `laboratorio/modelo/transaccion.py` | 125 | implementar `Orden.descuento` |
| E08 | `laboratorio/modelo/transaccion.py` | 130 | implementar `Orden.total` |
| E09 | `laboratorio/modelo/catalogo.py` | 15 | implementar `CarteraEstudios.__init__` |
| E09 | `laboratorio/modelo/catalogo.py` | 20 | implementar `CarteraEstudios.agregar` |
| E09 | `laboratorio/modelo/catalogo.py` | 25 | implementar `CarteraEstudios.obtener` |
| E09 | `laboratorio/modelo/catalogo.py` | 29 | implementar `CarteraEstudios.quitar` |
| E09 | `laboratorio/modelo/catalogo.py` | 34 | implementar `CarteraEstudios.todos` |
| E09 | `laboratorio/modelo/catalogo.py` | 38 | implementar `CarteraEstudios.__len__` |
| E09 | `laboratorio/modelo/catalogo.py` | 47 | implementar `CarteraEstudios.buscar` |
| E09 | `laboratorio/modelo/catalogo.py` | 52 | implementar `CarteraEstudios.ordenados` |
| E10 | `laboratorio/modelo/catalogo.py` | 67 | implementar `CarteraEstudios.resumen_por_tipo` |
| E11 | `laboratorio/funcional/reglas.py` | 23 | implementar `Regla.__call__` |
| E11 | `laboratorio/funcional/reglas.py` | 28 | implementar `Regla.y` |
| E11 | `laboratorio/funcional/reglas.py` | 33 | implementar `Regla.o` |
| E11 | `laboratorio/funcional/reglas.py` | 38 | implementar `Regla.negar` |
| E11 | `laboratorio/funcional/reglas.py` | 47 | implementar `precio_maximo` |
| E11 | `laboratorio/funcional/reglas.py` | 53 | implementar `de_tipo` |
| E11 | `laboratorio/funcional/reglas.py` | 59 | implementar `filtrar` |
| E11 | `laboratorio/funcional/reglas.py` | 65 | implementar `aplicar` |
| E12 | `laboratorio/concurrencia/tarea.py` | 15 | implementar `TareaPeriodica.__init__` |
| E12 | `laboratorio/concurrencia/tarea.py` | 20 | implementar `TareaPeriodica.run` |
| E12 | `laboratorio/concurrencia/tarea.py` | 25 | implementar `TareaPeriodica.detener` |
| E12 | `laboratorio/servicio/servicio.py` | 39 | implementar `ServicioLaboratorio.Monitor.__init__` |
| E12 | `laboratorio/servicio/servicio.py` | 43 | implementar `ServicioLaboratorio.Monitor.ejecutar` |
| E12 | `laboratorio/servicio/servicio.py` | 125 | implementar `ServicioLaboratorio.revisar` |
| E12 | `laboratorio/servicio/servicio.py` | 129 | implementar `ServicioLaboratorio.iniciar_monitor` |
| E12 | `laboratorio/servicio/servicio.py` | 133 | implementar `ServicioLaboratorio.detener_monitor` |
| E13 | `laboratorio/persistencia/conexion.py` | 42 | implementar `abrir` |
| E13 | `laboratorio/persistencia/conexion.py` | 49 | implementar `transaccion` |
| E13 | `laboratorio/persistencia/repositorios.py` | 55 | implementar `RepositorioEstudio.guardar` |
| E13 | `laboratorio/persistencia/repositorios.py` | 60 | implementar `RepositorioEstudio.guardar_varios` |
| E13 | `laboratorio/persistencia/repositorios.py` | 64 | implementar `RepositorioEstudio.obtener` |
| E13 | `laboratorio/persistencia/repositorios.py` | 68 | implementar `RepositorioEstudio.todos` |
| E13 | `laboratorio/persistencia/repositorios.py` | 73 | implementar `RepositorioEstudio._mapear` |
| E13 | `laboratorio/persistencia/repositorios.py` | 81 | implementar `RepositorioPaciente.guardar` |
| E13 | `laboratorio/persistencia/repositorios.py` | 85 | implementar `RepositorioPaciente.obtener` |
| E13 | `laboratorio/persistencia/repositorios.py` | 89 | implementar `RepositorioPaciente.todos` |
| E13 | `laboratorio/persistencia/repositorios.py` | 93 | implementar `RepositorioPaciente._mapear` |
| E13 | `laboratorio/persistencia/repositorios.py` | 112 | implementar `RepositorioOrden.guardar` |
| E13 | `laboratorio/persistencia/repositorios.py` | 116 | implementar `RepositorioOrden.obtener` |
| E13 | `laboratorio/persistencia/repositorios.py` | 120 | implementar `RepositorioOrden.todos` |
| E13 | `laboratorio/persistencia/repositorios.py` | 125 | implementar `RepositorioOrden._mapear` |
| E14 | `laboratorio/modelo/transaccion.py` | 135 | implementar `Orden.__getstate__` |
| E14 | `laboratorio/modelo/transaccion.py` | 140 | implementar `Orden.__setstate__` |
| E14 | `laboratorio/persistencia/respaldo.py` | 16 | implementar `respaldar` |
| E14 | `laboratorio/persistencia/respaldo.py` | 26 | implementar `restaurar` |
| E14 | `laboratorio/servicio/servicio.py` | 142 | implementar `ServicioLaboratorio.respaldar` |
| E15 | `laboratorio/eventos/oyentes.py` | 26 | implementar `OyenteMemoria.notificar` |
| E15 | `laboratorio/eventos/oyentes.py` | 37 | implementar `OyenteCola.notificar` |
| E15 | `laboratorio/eventos/oyentes.py` | 42 | implementar `OyenteCola.pendientes` |
| E15 | `laboratorio/servicio/servicio.py` | 61 | implementar `ServicioLaboratorio.__enter__` |
| E15 | `laboratorio/servicio/servicio.py` | 70 | implementar `ServicioLaboratorio.__exit__` |
| E15 | `laboratorio/servicio/servicio.py` | 75 | implementar `ServicioLaboratorio.suscribir` |
| E15 | `laboratorio/servicio/servicio.py` | 79 | implementar `ServicioLaboratorio._emitir` |
| E15 | `laboratorio/servicio/servicio.py` | 84 | implementar `ServicioLaboratorio.registrar_estudio` |
| E15 | `laboratorio/servicio/servicio.py` | 88 | implementar `ServicioLaboratorio.registrar_paciente` |
| E15 | `laboratorio/servicio/servicio.py` | 92 | implementar `ServicioLaboratorio.pacientes` |
| E15 | `laboratorio/servicio/servicio.py` | 97 | implementar `ServicioLaboratorio.abrir` |
| E15 | `laboratorio/servicio/servicio.py` | 101 | implementar `ServicioLaboratorio.agregar_linea` |
| E15 | `laboratorio/servicio/servicio.py` | 105 | implementar `ServicioLaboratorio.cambiar_estado` |
| E15 | `laboratorio/servicio/servicio.py` | 110 | implementar `ServicioLaboratorio.ordenes` |
| E15 | `laboratorio/servicio/servicio.py` | 114 | implementar `ServicioLaboratorio._requerir` |
| E16 | `laboratorio/servicio/servicio.py` | 148 | implementar `ServicioLaboratorio.conteo_por_estado` |
| E16 | `laboratorio/servicio/servicio.py` | 153 | implementar `ServicioLaboratorio.ingresos_por_tipo` |
| E16 | `laboratorio/servicio/servicio.py` | 158 | implementar `ServicioLaboratorio.top_estudios` |
| E16 | `laboratorio/servicio/servicio.py` | 163 | implementar `ServicioLaboratorio.ticket_promedio` |
