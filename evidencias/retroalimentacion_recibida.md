# Retroalimentacion recibida y aplicada

## Comentario recibido

Quien reviso mi trabajo: Juan José Villamil

Comentario tecnico recibido:

"Revisando tu código, veo que usas nombres de columnas que no existen en el archivo CSV original. Por ejemplo, en main.py usas `cantidad` pero la columna real se llama `cantidad_producida`. También tus rutas apuntan a carpetas que no están (`datos/` en lugar de `data/`, `resultado/` en lugar de `resultados/`). Además, los nombres de los archivos que generas no coinciden con lo que pide la actividad. Asegúrate de revisar el CSV real con `01_explorar_datos.py` para conocer las columnas exactas antes de escribir el código."
## Analisis del comentario

Por que ese comentario era util?

El comentario fue útil porque señaló errores concretos y específicos que de otra forma habría pasado por alto. En lugar de decir genéricamente "tiene errores", identificó exactamente qué estaba mal: nombres de columnas, rutas de carpetas y nombres de archivos. También dio una pista práctica: usar `01_explorar_datos.py` para conocer la estructura real del CSV antes de programar. Esto me enseñó a no asumir nombres de columnas o rutas, sino a verificarlos siempre contra los datos reales.
## Mejoras aplicadas a partir de la retroalimentacion

| Mejora aplicada | Motivo | Archivo o evidencia modificada |
|---|---|---|
| Corrección de ruta de carpeta de datos | Apuntaba a `datos/` cuando la carpeta real es `data/` | `src/main.py` — línea 14 |
| Corrección de nombre de columna en groupby y suma total | Usaba `cantidad` en lugar de `cantidad_producida` | `src/main.py` — líneas 24 y 34 |
| Corrección de carpeta de salida | Apuntaba a `resultado/` cuando debe ser `resultados/` | `src/main.py` — línea 15 |
| Creación automática de carpeta de resultados | Los scripts fallaban si la carpeta no existía previamente | `src/main.py` y `src/generar_grafico.py` — se agregó `mkdir()` |
| Corrección de nombres de archivos de salida | Generaba `resumen_finca.csv` y `reporte.txt` en vez de los nombres correctos | `src/main.py` — líneas 46-47 |
| Corrección de columna y nombre de archivo en gráfico | Usaba `total` en vez de `total_produccion` y `grafico.png` en vez de `grafico_produccion.png` | `src/generar_grafico.py` — líneas 12, 13 y 19 |

