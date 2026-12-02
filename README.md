# Mesa de Partes Digital en Salud

Prototipo de consola en Python 3 para registrar, priorizar, consultar y guardar solicitudes sanitarias durante emergencias (sismos, inundaciones, huaicos).

**Curso:** Fundamentos de Programación (CIIN1205P) – UPN
**Actividad:** Evaluación Final – Desafío del Curso

## Problema
En los establecimientos de salud, las solicitudes se registran a mano en cuadernos y fichas. Esto causa demoras, pérdida de documentos y no permite atender primero los casos más graves. Este prototipo digitaliza el proceso según la Ley N.° 31170 (mesas de partes digitales).

## Funcionalidades
- Registro de expedientes con código único automático (EXP-1001, EXP-1002, ...).
- Validación de datos: nombre no vacío, DNI de 8 dígitos, teléfono de 9 dígitos, tipo de solicitud (1 a 5) y gravedad (alta, media, baja).
- Inserción ordenada por prioridad: alta (3) → media (2) → baja (1).
- Consulta de expedientes por código o DNI (búsqueda lineal).
- Listado priorizado de mayor a menor urgencia.
- Persistencia en `expedientes.txt`: los datos se conservan al cerrar el programa.

## Estructura del proyecto
| Archivo | Descripción |
| --- | --- |
| `main.py` | Menú principal y coordinación de las operaciones. |
| `validaciones.py` | Funciones de validación de datos y prioridad. |
| `expedientes.py` | Inserción ordenada, búsqueda, listado y manejo del archivo. |
| `expedientes.txt` | Archivo de datos (se crea al registrar el primer expediente). |
| `capturas/` | Evidencias de ejecución y pruebas. |

## Cómo ejecutar
1. Tener instalado Python 3.
2. Descargar o clonar el repositorio.
3. Abrir una terminal en la carpeta del proyecto.
4. Ejecutar:
   ```
   python main.py
   ```

## Menú
1. Registrar solicitud
2. Consultar expediente (por código o DNI)
3. Ver listado priorizado
4. Salir (guarda los datos)

## Casos de prueba
| ID | Caso | Resultado esperado |
| --- | --- | --- |
| CP-01 | Registro válido de emergencia crítica | Genera EXP-1001 y lo guarda en el archivo |
| CP-02 | DNI incorrecto | Rechaza el dato y vuelve a pedirlo |
| CP-03 | Ordenamiento por prioridad | Alta → media → baja |
| CP-04 | Consulta de expediente existente | Muestra la ficha completa |
| CP-05 | Consulta de expediente inexistente | Muestra "Expediente no encontrado" |
| CP-06 | Listado sin expedientes | Muestra "No hay expedientes registrados" |
| CP-07 | Persistencia tras reiniciar | Recupera los datos y continúa el correlativo |

## Capturas
![Registro de expediente](capturas/Captura 1.png)
![Listado priorizado](capturas/Captura 3.png)
![Archivo expedientes.txt](_pycache_/expedientes.txt)

## Integrantes
- Marlon Anthony Bravo 
- Jose Carlos Altamirano Chircca 
- Gian Luka Julder Criollo Jeronimo 
- Bryan Roberto Tupac Huaman 
- Piero Alexander Untiveros Rodas 