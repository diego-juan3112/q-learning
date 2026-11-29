---
id: P2-00
titulo: "[P2-00] Preparar mi entorno de trabajo y verificar Taxi-v4"
milestone: "Integrante 2 · Taxi-v4"
asignados: [diego-juan3112]
labels: [integrante-2-taxi, "tipo:configuracion"]
depende_de: []
rids: [R-7-d]
---

## 🎯 Objetivo
Tener el repositorio clonado, el entorno virtual con las dependencias, los hooks de autoría activos y la celda §1 de `Qlearning_Taxi.ipynb` corriendo sin errores con **Gymnasium ≥ 1.3** (Taxi-v4 no existe en versiones anteriores).

## 📚 Qué vas a aprender
- Para qué sirve un entorno virtual y por qué fijamos versiones (Taxi-v3 → Taxi-v4 en Gymnasium 1.3).
- Qué es un *git hook* y cómo el proyecto protege la autoría del historial.
- El flujo de trabajo del equipo: una rama y un PR por issue.

## 📄 Requisitos que cubre
`R-7-d` (base para un notebook ejecutable).

## 📂 Archivos
- `notebooks/Qlearning_Taxi.ipynb` (solo ejecutar §1)

## 🔌 Contratos
- [`README.md`](../../README.md) · "Puesta en marcha"
- [`CONTRIBUTING.md`](../../CONTRIBUTING.md)
- [`contracts/00_convenciones.md`](../../contracts/00_convenciones.md)

## 🪜 Pasos sugeridos
1. Sigue la "Puesta en marcha" del README: `.venv`, `pip install -r requirements.txt`, `git config core.hooksPath .githooks`.
2. Configura `git config user.name` / `user.email` con el correo asociado a tu cuenta de GitHub.
3. Ejecuta la verificación del paso 5 del README: debe mostrar gymnasium ≥ 1.3 y `Taxi-v4 Discrete(6)`, y `git config core.hooksPath` debe imprimir `.githooks`.
4. Abre el notebook con el kernel del `.venv` y ejecuta §1.
5. Lee `AGENTS.md` y configura tu asistente de IA para que lo respete.

## ✅ Criterios de aceptación
- [ ] La verificación del paso 5 del README muestra gymnasium ≥ 1.3 y `Taxi-v4 Discrete(6)` (pega la salida en un comentario).
- [ ] `git config core.hooksPath` imprime `.githooks`.
- [ ] La §1 imprime gymnasium ≥ 1.3.
- [ ] Leí `CONTRIBUTING.md`, `AGENTS.md` y el contrato 31.

## 🧪 Cómo verificar
```bash
python -c "import gymnasium as gym; print('gymnasium', gym.__version__); print(gym.make('Taxi-v4').action_space, gym.make('Taxi-v4').spec.max_episode_steps)"
git config core.hooksPath
```

## 🔗 Dependencias
Ninguna.

## 🤖 Notas para la IA acompañante
Ayuda con los errores de instalación. **No** ejecutes `git commit` ni configures hooks por el estudiante: explica cada comando.
