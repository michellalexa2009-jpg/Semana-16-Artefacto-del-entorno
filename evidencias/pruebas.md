# Evidencias de pruebas

## Prueba 1: Verificacion de entorno

Comando ejecutado:

```bash
python src/00_verificar_entorno.py
```

Resultado obtenido:

Carpeta base del proyecto: C:\Users\PC\Downloads\Semana16_Artefacto_Final_PRO_ESTUDIANTE-main\Semana16_Artefacto_Final_PRO_ESTUDIANTE-main
Existe carpeta data: True
Existe carpeta resultados: True
Resultado: entorno base verificado.

## Prueba 2: Exploracion de datos

Comando ejecutado:

```bash
python src/01_explorar_datos.py
```

Resultado obtenido:

Archivo: C:\Users\PC\Downloads\Semana16_Artefacto_Final_PRO_ESTUDIANTE-main\Semana16_Artefacto_Final_PRO_ESTUDIANTE-main\data\produccion_final.csv
Filas y columnas: (1680, 9)
Columnas disponibles:
- fecha
- finca
- zona
- producto
- cantidad_producida
- unidad
- costo_estimado
- observacion
- responsable

Primeras 5 filas:
        fecha          finca       zona  ... costo_estimado      observacion responsable
0  2026-05-01    Santa Clara  occidente  ...       49952.07  revision equipo       Jorge
1  2026-05-02     La Pradera        sur  ...       76636.48  revision equipo         Ana
2  2026-05-03    El Progreso    oriente  ...      147555.13           normal      Carlos
3  2026-05-04  Los Arrayanes    oriente  ...      393510.25           lluvia       Diego
4  2026-05-05  Los Arrayanes  occidente  ...      231930.81           lluvia         Ana

[5 rows x 9 columns]

Resumen por producto:
          count       sum    mean
producto                         
huevos      399  41754.04  104.65
leche       449  22489.75   50.09
maiz        412  81246.12  197.20
yuca        420  60725.17  144.58

## Prueba 3: Ejecucion del proyecto final

Comando ejecutado:

```bash
python src/main.py
```

Resultado obtenido:

REPORTE FINAL DE PRODUCCION RURAL
----------------------------------
Registros analizados: 1680
Total general producido: 206215.08

Mayor resultado por finca y producto:
Finca: Monte Verde
Producto: maiz
Total: 18486.85

Entrega final generada.

Si, si lo generó. Apareció en resultados como "resumen_por_finca.csv"

## Prueba 4: Generacion del grafico

Comando ejecutado:

```bash
python src/generar_grafico.py
```

Resultado obtenido: Grafico generado en: C:\Users\PC\Downloads\Semana16_Artefacto_Final_PRO_ESTUDIANTE-main\Semana16_Artefacto_Final_PRO_ESTUDIANTE-main\resultados\grafico_produccion.png

Si, lo generó en "resultados"

## Prueba 5: Validacion final

Comando ejecutado:

```bash
python src/validar_entrega_final.py
```

Resultado obtenido:

TODO: registra cuantos criterios se cumplieron.
