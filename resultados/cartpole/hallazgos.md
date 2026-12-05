# Hallazgos - CartPole-v1
- Configuración final: alpha=0.1, gamma=0.995, episodios=20000, bins=(3, 3, 6, 6).
- Evaluación (100 episodios, semillas 31000-31099): Q-learning media=500.00 ± 0.00, éxito=100.0%; aleatorio media=22.61 +/- 11.94.
- ¿Se alcanzó el criterio? Sí; la recompensa media de Q-learning fue 500.00 (criterio mayor o igual a 475).
- Experimento más revelador de sección 8 por media final: epsilon_rapido (decaimiento_epsilon=0.999), media 500.00, desviación estándar 0.00 en los últimos 100 episodios.
- Actualización Q ilustrativa: episodio 20000, paso 129.
- Demostración: 3 episodios conservados (semillas [2026, 2027, 2028]); la acción elegida fue argmax Q en todos los 500 pasos del episodio tabulado.
- Mayor dificultad: discretizar las cuatro variables continuas en 324 estados sin perder demasiada información.
