---
id: P2-06
titulo: "[P2-06] Gráficas de desempeño e interpretación de Taxi (§7 · 4.5)"
milestone: "Integrante 2 · Taxi-v4"
asignados: [diego-juan3112]
labels: [integrante-2-taxi, "tipo:analisis", "seccion:4.5", sincronizacion]
depende_de: [P3-06]
rids: [R-4.5-a, R-4.5-b, R-4.5-c, R-4.5-d]
---

## 🎯 Objetivo
Generar las tres gráficas obligatorias para Taxi con las herramientas comunes y escribir, debajo de cada una, una interpretación basada en lo que **realmente** muestran.

## 📚 Qué vas a aprender
- A leer curvas con recompensas muy negativas al inicio (−200 a −800 por episodio) que luego se vuelven positivas.
- Por qué en Taxi, a diferencia de CartPole, **menos pasos en los episodios exitosos indica eficiencia**.
- A separar la información de todos los episodios de la de **solo los exitosos**.

## 📄 Requisitos que cubre
`R-4.5-a` recompensa con media móvil · `R-4.5-b` evolución de Q de un estado · `R-4.5-c` pasos por episodio · `R-4.5-d` títulos, ejes, unidades e interpretación real.

## 📂 Archivos
- `notebooks/Qlearning_Taxi.ipynb` → §7.

## 🔌 Contratos
- [`contracts/20_api_herramientas.md`](../../contracts/20_api_herramientas.md) §2

## 🪜 Pasos sugeridos
1. Actualiza tu rama con `main` para tener `herramientas-v1`.
2. `graficar_recompensa(res.historial, ventana=100)` + "📌 Interpretación": ¿en qué episodio la media pasa a positiva? ¿qué explica las fluctuaciones finales (ε mínimo, posición inicial aleatoria)?
3. `graficar_evolucion_q(res.instantaneas, estado, NOMBRES_ACCIONES)` para un estado de {{P2-05}} + interpretación.
4. `graficar_pasos(res.historial)` y `graficar_pasos(res.historial, solo_exitosos=True)` + interpretación (de ~200 pasos truncados a ~13 pasos por entrega).
5. Opcional: `graficar_exito` y una curva de acciones ilegales por episodio.

## ✅ Criterios de aceptación
- [ ] Las 3 gráficas obligatorias (pasos: todos y solo exitosos) con título, ejes y unidades.
- [ ] "📌 Interpretación" con al menos 2 cifras reales cada una.
- [ ] Se explica por qué reducir los pasos en los episodios exitosos indica eficiencia.

## 🧪 Cómo verificar
Restart & Run All de la §7.

## 🔗 Dependencias
**{{P3-06}} (`herramientas-v1`)**. Mientras tanto puedes avanzar en {{P2-05}}.

## 🤖 Notas para la IA acompañante
Pide los números al historial (`rolling(100).mean()` en episodios concretos) antes de redactar. Si una herramienta falla, comenta en {{P3-06}}; no edites `src/herramientas_rl.py`.
