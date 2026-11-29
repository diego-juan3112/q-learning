---
id: P3-04
titulo: "[P3-04] Herramientas para experimentos de hiperparámetros (4.6)"
milestone: "Integrante 3 · Herramientas, análisis y sustentación"
asignados: [aisc7]
labels: [integrante-3-herramientas, "tipo:implementacion", "seccion:4.6"]
depende_de: []
rids: [R-4.6-a, R-4.6-b]
---

## 🎯 Objetivo
Implementar el *runner* de experimentos y las herramientas para comparar configuraciones: curvas superpuestas y una tabla con **velocidad, estabilidad y resultado final**.

## 📚 Qué vas a aprender
- Cómo comparar entrenamientos de forma cuantitativa, no solo "a ojo".
- Cómo definir métricas de **velocidad** (primer episodio en que la media móvil alcanza un umbral) y **estabilidad** (desviación estándar final).
- Funciones de orden superior: recibir `fn_entrenar` como parámetro.

## 📄 Requisitos que cubre
`R-4.6-a` y `R-4.6-b` (herramientas que usan P1 y P2).

## 📂 Archivos
- `src/herramientas_rl.py` → sección 4.
- `tests/test_herramientas.py`

## 🔌 Contratos
- [`contracts/20_api_herramientas.md`](../../contracts/20_api_herramientas.md) §4
- [`contracts/schemas/experimentos.schema.json`](../../contracts/schemas/experimentos.schema.json)

## 🪜 Pasos sugeridos
1. `ejecutar_experimentos`: `{"base": fn(base)}` más, para cada variante, `fn({**base, **v["cambios"], "nombre": v["nombre"]})`. Imprime el progreso.
2. `comparar_experimentos`: media móvil de `metrica` por configuración, con leyenda = nombre y su cambio.
3. `resumen_experimentos`: columnas `cambio`, `episodio_umbral`, `media_final`, `std_final`, `tasa_exito_final`.
4. Pruebas con un `fn_entrenar` falso que devuelva historiales sintéticos conocidos (por ejemplo, rampas que alcanzan el umbral en episodios conocidos) para verificar `episodio_umbral` exacto.

## ✅ Criterios de aceptación
- [ ] Funciones de la sección 4 con las firmas del contrato.
- [ ] `resumen_experimentos` calcula exactamente velocidad, estabilidad y resultado final (prueba con datos sintéticos).
- [ ] Gráfica comparativa con leyenda clara.
- [ ] Ejemplo real en tu laboratorio con tu Q-learning de referencia (base + 2 variantes, pocos episodios).

## 🧪 Cómo verificar
```bash
python -m pytest -q tests/test_herramientas.py
```

## 🔗 Dependencias
Ninguna.

## 🤖 Notas para la IA acompañante
No guardes ningún estado global entre corridas; cada configuración debe entrenarse desde cero con su propia semilla (la de la config).
