# Bitacora de mejora continua

Completa esta tabla con minimo cuatro registros.

| No. | Error, debilidad o mejora detectada | Evidencia | Ajuste aplicado | Resultado despues del ajuste |
|---:|---|---|---|---|
| 1 | Ruta incorrecta de carpeta de datos: `datos/` en vez de `data/` (main.py) | El programa fallaba al buscar el CSV porque la carpeta real es `data/` | Se cambió `BASE_DIR / "datos" / ...` por `BASE_DIR / "data" / ...` | El archivo CSV se carga correctamente |
| 2 | Nombre de columna incorrecto: `cantidad` en vez de `cantidad_producida` (main.py) | El groupby y suma usaban `"cantidad"` que no existe en el CSV | Se reemplazó `["cantidad"]` por `["cantidad_producida"]` en groupby y suma total | Los cálculos de resumen y total general funcionan sin error |
| 3 | Los nombres de archivos de salida no coinciden con lo solicitado (main.py) | Se generaban `resumen_finca.csv` y `reporte.txt` en vez de `resumen_por_finca.csv` y `reporte_final.txt` | Se corrigieron los nombres en `guardar_resultados()` | Los archivos se generan con los nombres exactos esperados por la consigna |
| 4 | Carpeta de salida no se creaba automáticamente (main.py y generar_grafico.py) | Si la carpeta `resultados/` no existía, el programa fallaba al intentar guardar archivos | Se agregó `OUTPUT_DIR.mkdir(parents=True, exist_ok=True)` en ambos scripts | Los scripts crean la carpeta `resultados/` si no existe, evitando errores de ruta |
| 5 | Nombre de columna incorrecto en gráfico: `total` en vez de `total_produccion` (generar_grafico.py) | El groupby del gráfico usaba `["total"]` que no existe en el resumen generado | Se cambió `["total"]` por `["total_produccion"]` | El gráfico se genera correctamente agrupando por la columna real |
| 6 | Nombre de archivo de salida incorrecto en gráfico (generar_grafico.py) | Se guardaba `grafico.png` en vez de `grafico_produccion.png` | Se cambió la constante `GRAFICO_FILE` al nombre esperado | El gráfico se guarda como `grafico_produccion.png` según lo solicitado |
## Version final

Explica brevemente que cambio entre la primera version y la version final:

La versión original contenía errores intencionales que impedían la ejecución correcta del flujo completo:
- **Rutas equivocadas**: apuntaban a carpetas que no existen (`datos/`, `resultado/`).
- **Columnas incorrectas**: usaban nombres que no coincidían con las columnas reales del CSV (`cantidad` en vez de `cantidad_producida`, `total` en vez de `total_produccion`).
- **Falta de creación de directorios**: no se garantizaba que la carpeta `resultados/` existiera antes de escribir archivos.
- **Nombres de archivos fuera de especificación**: los archivos generados no coincidían con los nombres solicitados en la consigna.

En la versión final se corrigieron todos estos puntos, alineando rutas, nombres de columnas y nombres de archivos con lo esperado. El flujo ahora funciona sin errores: `main.py` genera `resultados/resumen_por_finca.csv` y `resultados/reporte_final.txt`, y `generar_grafico.py` genera `resultados/grafico_produccion.png`.

