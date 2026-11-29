# Q-learning tabular · CartPole-v1 y Taxi-v4

Actividad final de **Sistemas Inteligentes I**, Ingeniería de Sistemas y Computación, Universidad de Caldas.

Dos agentes aprenden con **Q-learning tabular** a resolver dos problemas muy distintos:

| | CartPole-v1 | Taxi-v4 |
|---|---|---|
| Problema | Mantener una barra en equilibrio sobre un carro | Recoger un pasajero y llevarlo a su destino |
| Estados | 4 variables **continuas** (se discretizan) | 500 estados **discretos** |
| Acciones | 2 (← / →) | 6 (4 movimientos, recoger, dejar) |
| Meta | Recompensa media ≥ 475 en 100 episodios | Éxito ≥ 95 % y recompensa media positiva |
| Notebook | [`notebooks/Qlearning_CartPole.ipynb`](notebooks/Qlearning_CartPole.ipynb) | [`notebooks/Qlearning_Taxi.ipynb`](notebooks/Qlearning_Taxi.ipynb) |

El análisis no se queda en "funciona": cada notebook muestra **qué aprendió el agente, cómo lo aprendió, cómo representa ese conocimiento en la tabla Q y cómo lo usa para decidir**, con la sustitución numérica de actualizaciones reales de Q.

## Integrantes

| Integrante | Rol |
|---|---|
| [@SilvaG35083](https://github.com/SilvaG35083) | CartPole-v1 |
| [@diego-juan3112](https://github.com/diego-juan3112) | Taxi-v4 |
| [@aisc7](https://github.com/aisc7) | Herramientas de análisis, evaluación y sustentación |

## Puesta en marcha (5 minutos)

Requisitos: **Python 3.11–3.13** y **Git**.

```bash
# 1. Clonar
git clone https://github.com/diego-juan3112/q-learning.git
cd q-learning

# 2. Entorno virtual
python -m venv .venv
# Windows (PowerShell):  .venv\Scripts\Activate.ps1
# Windows (Git Bash):    source .venv/Scripts/activate
# Linux / macOS:         source .venv/bin/activate

# 3. Dependencias
python -m pip install --upgrade pip
pip install -r requirements.txt

# 4. Activar los hooks del proyecto (una sola vez por clon)
git config core.hooksPath .githooks

# 5. Verificar que todo funciona
python -c "import gymnasium as gym; print('gymnasium', gym.__version__); [print(i, gym.make(i).action_space) for i in ('CartPole-v1', 'Taxi-v4')]"
git config core.hooksPath          # debe imprimir: .githooks

# 6. Abrir los notebooks
jupyter lab
```

El paso 5 debe mostrar gymnasium **≥ 1.3**, `CartPole-v1 Discrete(2)` y `Taxi-v4 Discrete(6)`. Si falla, revisa que el `.venv` esté activo y repite el paso 3.

## Estructura

```
notebooks/      Los dos entregables (+ laboratorio/ para borradores personales)
src/            contratos.py (validación y E/S de resultados) · herramientas_rl.py (gráficas, evaluación, demo)
contracts/      Acuerdos de interfaz entre integrantes (API, schemas, estructura de notebooks, rúbrica)
configs/        Configuraciones de entrenamiento y experimentos (JSON)
resultados/     Resultados pequeños y versionados de cada entorno
docs/           Enunciado, cuerpo de las issues, análisis y guion del video
tests/          Pruebas de las herramientas comunes (las agrega el Integrante 3)
```

## ¿Vas a contribuir?

Lee [`CONTRIBUTING.md`](CONTRIBUTING.md): flujo de ramas, issues por milestone y reglas de autoría. Si trabajas con un asistente de IA, este debe seguir [`AGENTS.md`](AGENTS.md).

## Documentación de referencia

- [CartPole-v1](https://gymnasium.farama.org/environments/classic_control/cart_pole/) · [Taxi-v4](https://gymnasium.farama.org/environments/toy_text/taxi/) · [Gymnasium](https://gymnasium.farama.org/)
- Enunciado con identificadores de requisito: [`docs/enunciado.md`](docs/enunciado.md)
