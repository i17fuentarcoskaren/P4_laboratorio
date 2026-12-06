# Laboratorio de análisis clínicos — ESQUELETO para el estudiante

Miniproyecto individual de 4 semanas · Tecnologías de Programación · Maestría en Sistemas
Computacionales · TecNM, Instituto Tecnológico de Orizaba.

## Dominio
Un laboratorio de análisis clínicos procesa estudios de hematología, química e imagen por días de procesamiento. Requiere gestionar órdenes, descuentos por convenio y alertar las órdenes cuyo resultado excede el tiempo comprometido.

| Elemento | Concreción |
|---|---|
| Base abstracta | `Estudio` |
| Subtipos | `Hematologia` [HEM], `Quimica` [QUI], `Imagen` [IMG] |
| Capacidades | `Urgente`, `Domiciliario` (recargos por deducir: §6 del DOCX) |
| Actor | `Paciente` [PAC] con niveles BASICO / PLATA / ORO |
| Transacción | `Orden` [ORD] con `Orden.Linea` anidada |
| Catálogo | `CarteraEstudios` |
| Fachada | `ServicioLaboratorio` (plazo: 2 días) |

## Instrucciones
```bash
python3.13 -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[dev]"            # agrega ,web si usas NiceGUI
pytest                              # 14 pruebas de aceptación (pruebas_modelo.py)
ruff check . && mypy                # calidad: ambos sin errores
python -m laboratorio.app datos.db   # crea la base de demostración
python -m laboratorio.ui.<tu_ui>     # ejecuta tu interfaz
```

## Video de demostración (OBLIGATORIO)

En el siguiente video se presenta el funcionamiento del sistema
Laboratorio de análisis clínicos, mostrando el registro de estudios,
pacientes, gestión de órdenes, reportes y monitor de alertas.

**Enlace:** [Ver video de demostración](https://drive.google.com/drive/folders/1BFzftDAEgRmatYc9UfmlaytnM2IOts9I?usp=sharing)


## Justificación de la tecnología de UI
Para el desarrollo de la interfaz se eligió CustomTkinter, ya que te permite crear aplicaciones de escritorio en Python mediante componentes gráficos.
La aplicación se organizó en seis módulos: Inicio, Estudios, Pacientes, O´rdenes, Reportes y Monitor, facilitando la navegación y administración de la misma.
La interfaz se comunica cn el sistema mediante app.controlador, respetando la separación de responsabilidades y evitando ejcutar consultas SQL directamente desde la capa gráfica

Para comunicar los eventos generados por hilos del monitor se utiliza OyenteCola, que almacena las notificaciones mediante queue.Queue. La interfaz consulta loos eventos pendientes mediante el método after() permitiendo actualizar los componentes gráficos desde el hilo principal.


## Decisiones de diseño

1. **Clase anidada `Orden.Linea` (composición).** Decidí mantener la clase `Linea` dentro de `Orden` porque representa una parte de la transacción y no tiene sentido que exista de manera independiente. Cad línea contiene un estudio, los días de procesamiento y una referencia a la orden a la que pertenece.

2. **Resolución de la colisión del método `recarDecisiones deducidas (pensamiento crítico)

Las constantes y reglas del dominio se contrastaron con los ejemplos proporcionados en la sección 6 de la especificación del proyecto.go()`.** La clase `Imagen` hereda de las capacidades `Urgente` y `Domiciliario`, las cuales contienen un método con el mismo nombre. Decidí resolver explícitamente esta colisión mediante la combinación aditiva de ambos recargos, obteniendo un 35 % (25 % de Urgente y 10 % de Domiciliario). De esta manera, evito que únicamente se aplique el recargo de la primera clase encontrada en el orden de resolución de métodos (MRO).

3. **Patrón Singleton en `Nivel`.** Utilicé el método `__new__` para garantizar que exista una única instancia de cada nivel concreto: `Basico`, `Plata` y `Oro`. Esto permite reutilizar las instancias y aplicar los descuentos correspondientes mediante polimorfismo, sin crear objetos innecesarios.

4. **Separación de la interfaz gráfica y la base de datos.** Decidí que la interfaz gráfica se comunique con el sistema exclusivamente mediante la clase `Controlador`. Las consultas SQL se encuentran en el paquete `persistencia`, mientras que las reglas de negocio se mantienen en el modelo y el servicio. Esto permite modificar la interfaz sin afectar directamente la lógica del sistema o la base de datos.

5. **Abstracción y polimorfismo en `Estudio`.** Utilicé una clase base abstracta para definir las características comunes de `Hematologia`, `Quimica` e `Imagen`. Cada subtipo implementa su propio cálculo de tarifa, lo que permite trabajar con diferentes estudios mediante un contrato común y evita duplicar código.

6. **Control de concurrecia mediante `threading.Lock`.** Utilicé candados para proteger los recursos compartidos, como el contador de claves y las operaciones correspondientes sobre las órdenes. Esta decisión permite evitar condiciones de carrera cuando diferentes hilos intentan acceder o modificar información simultáneamente.

7. **Detención cooperativa del monitor.** Implementé el monitor mediante `threading.Thread` y `threading.Event`, permitiendo que las tareas de vigilancia se ejecuten periódicamente sin bloquear la interfaz gráfica. El uso de `Event` permite solicitar la detención del hilo e interrumpir su espera de manera controlada.

8. **Patrón Observer para la comunicación de eventos.** Utilicé las clases `Oyente`, `OyenteMemoria` y `OyenteCola` para desacoplar el servicio de la interfaz gráfica. Los eventos generados por el monitor se almacenan en una cola y la interfaz los consulta mediante `after()` cada 500 milisegundos, evitndo que el hilo secundario modifique directamente los componentes gráficos.

9. **Patrón Repositorio para la persistencia.** Decidí utilizar repositoios independientes para estudios, pacientes y órdenes. Esto permite concentrar las operaciones SQL en clases específicas, facilitando el mantenimiento del código y respetando la separación de responsabilidades.

10. **Control de estados mediante una tabla de transiciones.** Utilicé la tabla `TRANSICIONES` dentro de la clase `Orden` para establecer los cambios de estado permitidos. Esta decisión evita operaciones inválidas, como regresar una orden CERRADA al estado ABIERTA, y garantiza que las transacciones respeten las reglas del dominio.

11. **Diseño de la tabla `lineas` en SQLite.** Decidí almacenar las líneas de las órdenes en una tabla independiente, utilizando la clave de la orden y la posición de la línea como identificador compuesto. Esto permite almacenar varios estudios dentro de una misma orden y conservar su organización al reconstruir los objetos desde la base de datos.

12. **Encapsulamiento y validación de atributos.** Utilicé propiedades y métodos de validación para controlar los valores de los atributos, como el nombre, el precio base, el correo electrónico y los días de procesamiento. Esto permite proteger el estado interno de los objetos y evitar el registro de información inválida.>

## Decisiones deducidas (pensamiento crítico)

Para determinar las constantes y reglas del dominio se analizaron los ejemplos proporcionados en la especificación del proyecto. Se contrastaron las posibles fórmulas mediante cálculos matemáticos y se utilizaron las pruebas de aceptación para comprobar los resultados.

**Documento:** [Consultar documento de deducciones](./Deducciones.pdf)


## Capturas
### Módulo de estudios
Registro y administración de los estudios de hematología, química e imagen.

![Módulo de estudios](capturas/Estudios.png)

### Módulo de pacientes
Registro de pacientes con los niveles de convenio BASICO, PLATA y ORO.

![Módulo de pacientes](capturas/Pacientes.png)

### Módulo de órdenes
Visualización de las órdenes de servicio y sus cuatro estados: ABIERTA, EN_CURSO, CERRADA y CANCELADA.

![Módulo de órdenes](capturas/Ordenes.png)

### Monitor de órdenes
Visualización de los eventos y alertas generados por el monitor de órdenes.

![Monitor de órdenes](capturas/Monitor.png)

## Requisitos de entrega
1. Todo en Git salvo el video (su enlace va arriba).
2. Al menos un commit por grupo E02–E16 y etiquetas `s1`, `s2`, `s3`.
3. Diagrama de clases ACTUALIZADO en `diagramas/` y `BITACORA_IA.md` completa.
4. `datos.db` con ≥ 6 estudios, 3 pacientes y 4 ordenes (una por estado).
5. El docente ejecutará SU copia original de `pruebas_modelo.py`.
