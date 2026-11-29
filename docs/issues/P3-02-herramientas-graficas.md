---
id: P3-02
titulo: "[P3-02] Herramientas de gráficas de desempeño y evolución de Q (4.5)"
milestone: "Integrante 3 · Herramientas, análisis y sustentación"
asignados: [aisc7]
labels: [integrante-3-herramientas, "tipo:implementacion", "seccion:4.5", "seccion:4.4"]
depende_de: []
rids: [R-4.5-a, R-4.5-b, R-4.5-c, R-4.5-d, R-4.4-c]
---

## 🎯 Objetivo
Implementar las funciones de gráficas comunes a ambos entornos: recompensa con media móvil, pasos por episodio (todos o solo los exitosos), tasa de éxito y evolución de Q de un estado, más la tabla `evolucion_estado`.

## 📚 Qué vas a aprender
- Buenas prácticas de visualización: títulos, ejes con unidades, leyendas, serie cruda transparente + tendencia.
- Media móvil y su efecto en la lectura de curvas ruidosas.
- Diseñar funciones reutilizables con `ax=None` (se pueden combinar en subplots).

## 📄 Requisitos que cubre
`R-4.5-a`, `R-4.5-b`, `R-4.5-c`, `R-4.5-d` (las gráficas que usan P1 y P2) · `R-4.4-c` (`evolucion_estado`).

## 📂 Archivos
- `src/herramientas_rl.py` → sección 2.
- `tests/test_herramientas.py`

## 🔌 Contratos
- [`contracts/20_api_herramientas.md`](../../contracts/20_api_herramientas.md) §2 y §6
- [`contracts/00_convenciones.md`](../../contracts/00_convenciones.md) → "Gráficas"

## 🪜 Pasos sugeridos
1. `media_movil` con `pd.Series(...).rolling(ventana, min_periods=1).mean()`.
2. `graficar_recompensa`: serie cruda con `alpha≈0.25` + media móvil gruesa; ejes "Episodio" y "Recompensa acumulada"; título por defecto.
3. `graficar_pasos`: mismo estilo; con `solo_exitosos=True` filtra `exito` y lo indica en el título.
4. `graficar_exito`: media móvil de `exito` (0–1).
5. `evolucion_estado`: DataFrame con índice = episodio de la instantánea, una columna por acción y `accion_preferida`.
6. `graficar_evolucion_q`: una línea por acción y líneas verticales donde cambia `accion_preferida`.
7. Pruebas: cada función devuelve un `Figure` con título y etiquetas no vacías; `evolucion_estado` tiene tantas filas como instantáneas. Usa `matplotlib.use("Agg")` en las pruebas.

## ✅ Criterios de aceptación
- [ ] Las funciones de la sección 2 implementadas con las firmas del contrato.
- [ ] Todas ponen título, ejes con unidades y leyenda cuando hay varias series.
- [ ] Aceptan `ax` para componer subplots.
- [ ] Pruebas en verde con el fixture.
- [ ] Ejemplo visual con el fixture en tu laboratorio (captura en un comentario de la issue).

## 🧪 Cómo verificar
```bash
python -m pytest -q tests/test_herramientas.py
```

## 🔗 Dependencias
Ninguna.

## 🤖 Notas para la IA acompañante
Mantén un estilo visual consistente entre funciones (mismos colores por acción en ambos entornos). No pongas interpretaciones dentro de las funciones: eso lo escriben P1 y P2 con sus datos.
