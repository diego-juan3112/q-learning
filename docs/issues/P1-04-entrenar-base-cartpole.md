---
id: P1-04
titulo: "[P1-04] Entrenar la configuración base de CartPole y buscar el criterio ≥ 475 (§5)"
milestone: "Integrante 1 · CartPole-v1"
asignados: [SilvaG35083]
labels: [integrante-1-cartpole, "tipo:implementacion", "seccion:4.3", "seccion:4.7"]
depende_de: []
rids: [R-4.3-c, R-4.7-e]
---

## 🎯 Objetivo
Entrenar la configuración **base** hasta conseguir un agente que se acerque o supere una recompensa media ≥ 475, guardar los resultados con el formato del contrato y documentar el proceso de ajuste, incluidos los intentos que no funcionaron.

## 📚 Qué vas a aprender
- Que ajustar RL es experimental: se cambia **una cosa a la vez** y se observa la curva.
- Qué palancas existen en CartPole tabular: bins del ángulo y de la velocidad angular, γ cercano a 1, decaimiento de ε lo bastante lento y número de episodios.
- Por qué un agente puede "olvidar" (la curva sube y luego cae) y cómo lo atenúan α y ε pequeños al final.

## 📄 Requisitos que cubre
`R-4.3-c` ciclo de entrenamiento ejecutado · `R-4.7-e` criterio de desempeño (o análisis de causas).

## 📂 Archivos
- `notebooks/Qlearning_CartPole.ipynb` → §5.
- `configs/cartpole_base.json`
- `resultados/cartpole/base.*` (vía `guardar_resultado`).

## 🔌 Contratos
- [`contracts/50_resultados.md`](../../contracts/50_resultados.md)
- [`contracts/10_api_entrenamiento.md`](../../contracts/10_api_entrenamiento.md)

## 🪜 Pasos sugeridos
1. Entrena con tu config actual y mira la media de los últimos 100 episodios del historial (sin exploración será mayor: la evaluación formal va en {{P1-08}}).
2. Haz una **evaluación rápida** greedy (20–30 episodios, sin explorar) para estimar el desempeño real.
3. Si no llega, cambia **un** factor por intento y anota cada intento en una tabla de bitácora (config → media greedy). Ideas: más bins en θ y θ̇, γ = 0,99–0,999, más episodios, decaimiento de ε más lento y α con decaimiento.
4. Cuando tengas la mejor versión, fíjala en `configs/cartpole_base.json` y entrena **una vez más desde cero** con esa config (reproducible).
5. `guardar_resultado(res, "../resultados/cartpole", "base")`.
6. Resume en Markdown: tiempo de entrenamiento, media de los últimos 100 episodios y si parece cumplir el criterio.

## ✅ Criterios de aceptación
- [ ] `configs/cartpole_base.json` final, validado.
- [ ] Entrenamiento reproducible (misma semilla → mismo historial).
- [ ] Tabla de bitácora con al menos 2 intentos de ajuste y su resultado.
- [ ] `resultados/cartpole/base.{config.json,Q.npy,historial.csv,trazas.json,instantaneas.npz}` existen y pesan menos de 5 MB en total.
- [ ] Estimación del desempeño greedy y comparación preliminar con el criterio ≥ 475.

## 🧪 Cómo verificar
```python
r2 = cargar_resultado("../resultados/cartpole", "base")
validar_trazas(r2.trazas); validar_historial(r2.historial)
```

## 🔗 Dependencias
Ninguna (usa tu propio trabajo de {{P1-02}} y {{P1-03}}).

## 🤖 Notas para la IA acompañante
Si el criterio no se alcanza tras varios intentos razonables, **no fuerces** trucos que rompan el contrato (por ejemplo, modificar la recompensa del entorno sin decirlo). Ayuda a documentar causas plausibles respaldadas por datos (estados nunca visitados, discretización gruesa). El análisis formal de causas se cierra en {{P1-08}}.
