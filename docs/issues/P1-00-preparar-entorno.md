---
id: P1-00
titulo: "[P1-00] Preparar mi entorno de trabajo y verificar CartPole-v1"
milestone: "Integrante 1 · CartPole-v1"
asignados: [SilvaG35083]
labels: [integrante-1-cartpole, "tipo:configuracion"]
depende_de: []
rids: [R-7-d]
---

## 🎯 Objetivo
Tener el repositorio clonado, el entorno virtual con las dependencias, los hooks de autoría activos y la celda §1 de `Qlearning_CartPole.ipynb` corriendo sin errores.

## 📚 Qué vas a aprender
- Para qué sirve un entorno virtual (`venv`) y por qué fijamos versiones (`requirements.txt`).
- Qué es un *git hook* y cómo el proyecto protege la autoría del historial (`.githooks/commit-msg`).
- El flujo de trabajo del equipo: una rama y un PR por issue.

## 📄 Requisitos que cubre
`R-7-d` (base para un notebook ejecutable de principio a fin).

## 📂 Archivos
- `notebooks/Qlearning_CartPole.ipynb` (solo ejecutar §1)

## 🔌 Contratos
- [`README.md`](../../README.md) · sección "Puesta en marcha"
- [`CONTRIBUTING.md`](../../CONTRIBUTING.md)
- [`contracts/00_convenciones.md`](../../contracts/00_convenciones.md)

## 🪜 Pasos sugeridos
1. Acepta la invitación de colaborador del repositorio (llega a tu correo de GitHub).
2. Sigue la "Puesta en marcha" del README: clonar, `.venv`, `pip install -r requirements.txt`, `git config core.hooksPath .githooks`.
3. Configura `git config user.name` / `user.email` con el **correo asociado a tu cuenta de GitHub**.
4. Ejecuta la verificación del paso 5 del README: debe mostrar gymnasium ≥ 1.3, `CartPole-v1 Discrete(2)` y `Taxi-v4 Discrete(6)`, y `git config core.hooksPath` debe imprimir `.githooks`.
5. Abre el notebook con el kernel del `.venv` y ejecuta §1.
6. Lee `AGENTS.md` y configura tu asistente de IA (si usas uno) para que lo respete.

## ✅ Criterios de aceptación
- [ ] La verificación del paso 5 del README muestra gymnasium ≥ 1.3 y ambos entornos (pega la salida en un comentario de esta issue).
- [ ] `git config core.hooksPath` imprime `.githooks`.
- [ ] La celda §1 del notebook imprime la versión de gymnasium (≥ 1.3).
- [ ] Leí `CONTRIBUTING.md`, `AGENTS.md` y el contrato 30.

## 🧪 Cómo verificar
```bash
python -c "import gymnasium as gym; print('gymnasium', gym.__version__); [print(i, gym.make(i).action_space) for i in ('CartPole-v1', 'Taxi-v4')]"
git config core.hooksPath
```

## 🔗 Dependencias
Ninguna.

## 🤖 Notas para la IA acompañante
Ayuda a diagnosticar errores de instalación (pygame en Windows, PowerShell `ExecutionPolicy` para activar el venv). **No** ejecutes `git commit` ni `git config core.hooksPath` por el estudiante: explícale qué hace cada comando.
