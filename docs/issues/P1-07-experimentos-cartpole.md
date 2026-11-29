---
id: P1-07
titulo: "[P1-07] Experimentos de hiperparámetros en CartPole: base + 2 variantes (§8 · 4.6)"
milestone: "Integrante 1 · CartPole-v1"
asignados: [SilvaG35083]
labels: [integrante-1-cartpole, "tipo:analisis", "seccion:4.6", sincronizacion]
depende_de: [P3-06]
rids: [R-4.6-a, R-4.6-b]
---

## 🎯 Objetivo
Comparar la configuración base con **al menos 2 variantes** que cambien **un solo hiperparámetro** cada una, y concluir cómo influye cada uno en la velocidad, la estabilidad y el resultado final.

## 📚 Qué vas a aprender
- El método experimental: formular una **hipótesis antes** de ejecutar y luego contrastarla.
- El papel de cada hiperparámetro: α (cuánto corrige), γ (cuánto importa el futuro), el decaimiento de ε (cuánto tiempo se explora) y la discretización (resolución del estado).
- A medir **velocidad** (episodio en que la media móvil alcanza un umbral), **estabilidad** (desviación estándar final) y **resultado final**.

## 📄 Requisitos que cubre
`R-4.6-a` base + 2 variantes, un hiperparámetro por variante · `R-4.6-b` comparar curvas, velocidad, estabilidad y resultados finales.

## 📂 Archivos
- `notebooks/Qlearning_CartPole.ipynb` → §8.
- `configs/cartpole_experimentos.json` (copia `configs/plantilla_experimentos.json` y adáptala a CartPole).
- `resultados/cartpole/experimentos.resumen.csv`

## 🔌 Contratos
- [`contracts/schemas/experimentos.schema.json`](../../contracts/schemas/experimentos.schema.json)
- [`contracts/20_api_herramientas.md`](../../contracts/20_api_herramientas.md) §4 (`ejecutar_experimentos`, `comparar_experimentos`, `resumen_experimentos`)

## 🪜 Pasos sugeridos
1. Elige 2 (o más) variantes con sentido para CartPole. Ejemplos: `gamma: 0.9` vs base `0.99`; `decaimiento_epsilon` más rápido; bins más gruesos (cambiar `discretizacion` cuenta como un solo cambio, pero necesitas una función `discretizar` para esos bins).
2. Escribe la **hipótesis** de cada variante en el JSON, antes de ejecutar.
3. `validar_experimentos(plan)`.
4. `resultados = ejecutar_experimentos(fn_entrenar, plan["base"], plan["variantes"])`, donde `fn_entrenar = lambda cfg: entrenar_qlearning(crear_env, cfg, discretizar_para(cfg), n_estados_para(cfg))`.
5. `comparar_experimentos(resultados, ventana=100)` y `resumen_experimentos(resultados, umbral=195)` (o el umbral que justifiques); guarda el resumen en CSV.
6. "📌 Interpretación" por variante: ¿se cumplió la hipótesis? ¿por qué?
7. Si la base no alcanzó ≥ 475, usa estos experimentos para respaldar las causas (R-4.7-e).

## ✅ Criterios de aceptación
- [ ] `configs/cartpole_experimentos.json` válido, con base + ≥2 variantes de 1 cambio y su hipótesis.
- [ ] Gráfica comparativa de curvas (media móvil) con leyenda.
- [ ] Tabla resumen de velocidad, estabilidad y resultado final, también guardada en `resultados/cartpole/experimentos.resumen.csv`.
- [ ] Interpretación por variante, contrastada con su hipótesis.

## 🧪 Cómo verificar
`validar_experimentos(plan)` en el notebook (el check `contratos` del PR lo repite) y Restart & Run All de la §8.

## 🔗 Dependencias
**{{P3-06}} (`herramientas-v1`)**. Puedes escribir el JSON y las hipótesis antes de que esté lista.

## 🤖 Notas para la IA acompañante
Los entrenamientos de CartPole pueden tardar. Sugiere reducir episodios **por igual** en todas las configuraciones si hace falta (y decirlo), nunca solo en una. No cambies 2 hiperparámetros en la misma variante sin advertirlo.
