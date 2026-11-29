---
id: P2-07
titulo: "[P2-07] Experimentos de hiperparámetros en Taxi: base + 2 variantes (§8 · 4.6)"
milestone: "Integrante 2 · Taxi-v4"
asignados: [diego-juan3112]
labels: [integrante-2-taxi, "tipo:analisis", "seccion:4.6", sincronizacion]
depende_de: [P3-06]
rids: [R-4.6-a, R-4.6-b]
---

## 🎯 Objetivo
Comparar la configuración base de Taxi con **al menos 2 variantes** de un solo cambio cada una y concluir cómo influye cada hiperparámetro en la velocidad, la estabilidad y el resultado final.

## 📚 Qué vas a aprender
- A formular una hipótesis antes de ejecutar y contrastarla después.
- El efecto de γ en la **propagación** del +20 (con γ bajo, el premio "no llega" a estados lejanos).
- El efecto de α y de la velocidad de decaimiento de ε.

## 📄 Requisitos que cubre
`R-4.6-a` base + 2 variantes de 1 cambio · `R-4.6-b` comparar curvas, velocidad, estabilidad y resultados finales.

## 📂 Archivos
- `notebooks/Qlearning_Taxi.ipynb` → §8.
- `configs/taxi_experimentos.json`
- `resultados/taxi/experimentos.resumen.csv`

## 🔌 Contratos
- [`contracts/schemas/experimentos.schema.json`](../../contracts/schemas/experimentos.schema.json)
- [`contracts/20_api_herramientas.md`](../../contracts/20_api_herramientas.md) §4

## 🪜 Pasos sugeridos
1. Copia `configs/plantilla_experimentos.json` (ya trae un ejemplo de Taxi) a `configs/taxi_experimentos.json` y ajusta la base a tu config final.
2. Elige y justifica 2+ variantes (por ejemplo `alpha`, `gamma`, `decaimiento_epsilon`) y escribe la hipótesis **antes** de ejecutar.
3. `validar_experimentos(plan)`, luego `ejecutar_experimentos`, `comparar_experimentos` y `resumen_experimentos(resultados, umbral=0)` (el umbral 0 indica cuándo la media pasa a positiva; justifica el que elijas).
4. Guarda el resumen en CSV y escribe un "📌 Interpretación" por variante, contrastado con su hipótesis.

## ✅ Criterios de aceptación
- [ ] `configs/taxi_experimentos.json` válido, con base + ≥2 variantes de 1 cambio y su hipótesis.
- [ ] Gráfica comparativa con leyenda.
- [ ] Tabla resumen (velocidad, estabilidad, resultado final) guardada en CSV.
- [ ] Interpretación por variante, contrastada con la hipótesis.

## 🧪 Cómo verificar
`validar_experimentos(plan)` en el notebook (el check `contratos` del PR lo repite) y Restart & Run All de la §8.

## 🔗 Dependencias
**{{P3-06}} (`herramientas-v1`)**. Puedes escribir el JSON y las hipótesis antes.

## 🤖 Notas para la IA acompañante
Con el mismo número de episodios en todas las configuraciones la comparación es justa. Si una variante "gana", pide al estudiante que explique el **mecanismo**, no solo el resultado.
