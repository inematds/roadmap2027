# Roadmap 2027 — de la conversación a la acción

[![Roadmap 2027: ¿todavía solo conversas con la IA?](guia/assets/banner-es.jpg)](https://inematds.github.io/roadmap2027/guia/es/)

**🇪🇸 [Español](README.es.md) · 🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md)**

## Qué es

¿Todavía solo conversas con la IA? En cuatro años pasó de **responder** a **trabajar y manejar la computadora por ti**.
Roadmap 2027 es un kit gratuito de INEMA que muestra lo que hicimos con la IA, año a año, desde 2022 hasta diciembre de 2026.
Te dice **en qué año de la IA te quedaste** y cuál es el siguiente paso, y muestra hacia dónde vamos en 2027, 2028, 2030 y después (los robots en el trabajo físico, 2032+).

| Año | La instrucción de la época | Lo que queríamos |
|---|---|---|
| 2022 | Respóndeme. | Conversar con la IA |
| 2023 | Produce para mí. | Producir contenido |
| 2024 | Aprende sobre mi negocio. | Crear asistentes especializados |
| 2025 | Construye para mí. | Crear sistemas sin dominar la programación |
| 2026 | Trabaja para mí. | Delegar trabajo a la IA |
| dic/2026 | Maneja la computadora por mí. | Dejar que la IA maneje la computadora |
| 2027? | Resuelve y mejora por tu cuenta. | Delegar objetivos completos (hipótesis) |

Cada fase tiene fecha y fuente en [LINHA.md](LINHA.md). El año indicado es aquel en que el tema se popularizó y todo el mundo empezó a hablar de él.

## 📖 Guía de uso

Guía completa (página de presentación + paso a paso): **https://inematds.github.io/roadmap2027/guia/es/**

🎬 Vídeo: https://www.youtube.com/watch?v=o1Z4W34C-PM

🎬 Vídeo: https://www.youtube.com/watch?v=ELQGlqniQbE

🎬 Vídeo: https://www.youtube.com/watch?v=metjnua1Ieg

🎬 Vídeo: https://www.youtube.com/watch?v=PewGsno91Ec

🎬 Vídeo: https://www.youtube.com/watch?v=sK8ug6J_e2s

## 🛠️ Construir desde cero

De una carpeta vacía a un kit en funcionamiento, con los prompts para Claude Code o Codex: **[PLAYBOOK.md](PLAYBOOK.md)**.

## Cuánto cuesta

La guía, la prueba de las 7 preguntas y el kit son gratuitos, sin registrarte. Solo hay costo si pegas las instrucciones en una IA: ahí aplica el límite del plan que ya usas. El kit no cobra por uso. Para los planes de IA, consulta el precio en el sitio oficial.

- **🧠 IA:** Hace las 7 preguntas en la conversación, arma el plan de 4 semanas y ejecuta las instrucciones del Entrenamiento 2027. Gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** La prueba de las 7 preguntas, la línea de tiempo y las predicciones funcionan en la página o en la terminal, sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a descubrir en qué año de la IA te quedaste, saber cuál es tu siguiente paso y ver qué se prevé para 2027, 2028, 2030 y después. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Prueba de las 7 preguntas](kit/roadmap.py)**: muestra tu año de la IA, cuántos pasos te faltan para llegar a diciembre de 2026 y cuál es el siguiente, con proyectos de INEMA para empezar.
- **[Línea de tiempo de la IA (en portugués)](LINHA.md)**: muestra qué se le pedía a la IA en cada fase, de 2022 a diciembre de 2026, con fechas y fuentes, y la hipótesis para 2027.
- **[Hacia dónde vamos](kit/dados.py)**: separa las predicciones de terceros, con autor y fecha, de las interpretaciones e hipótesis de INEMA para 2027, 2028, 2030 y 2032+.
- **[Instrucción para tu IA](kit/roadmap.py)**: le pide a tu IA que te haga las 7 preguntas, te diga tu año y prepare un plan de 4 semanas para que avances una fase.
- **[Entrenamiento 2027](kit/TREINO-2027.es.md)**: trae tres instrucciones para pegar en la IA: crear un juego con amigos, planear un trabajo largo y mostrar lo que hizo.

**Lo que viene incluido**

- **[Manual para construir desde cero (en portugués)](PLAYBOOK.md)**: enseña a rehacer el kit desde la carpeta vacía, con instrucciones listas para la IA que programa y una verificación en cada paso.
- **[Pruebas automáticas](tests/test_kit.py)**: comprueban que las fases estén en orden, que cada hito tenga fecha y enlace a la fuente y que el cálculo de tu año salga bien.
- **[Informe y mapa de INEMA](natal2026/)**: reúnen, en dos PDF en portugués, lo que INEMA construyó en 2026 y lo que propone para 2027, como plan y no como garantía.
- **[Entrenamiento 2027 en tres idiomas](kit/)**: trae las mismas tres instrucciones del Entrenamiento 2027 en portugués, inglés y español, con un archivo para cada idioma.
- **[Imágenes del proyecto](media/)**: ilustran el paso de la conversación a la acción, con una curva de 2022 a 2027 y una mano robótica sobre la tecla de ejecutar.

## El proceso de principio a fin

| paso | qué | comando | quién |
|---|---|---|---|
| 1 | Ver la línea de tiempo 2022 → 2027 | `python3 -m kit linha` | 🧠 tú |
| 2 | Responder las 7 preguntas y ver en qué año de la IA vives | `python3 -m kit meuano` | 🧠 tú + ⚙️ kit |
| 3 | Dar el siguiente paso indicado y hacer el proyecto de INEMA de esa fase | el enlace que muestra el kit | 🧠 tú |
| 4 | Ver hacia dónde vamos: 2027, 2028, 2030 y 2032+, con qué comprobar en cada fecha | `python3 -m kit horizonte` | 🧠 tú |
| 5 | ¿Sin terminal? Pega la instrucción en tu IA para que te haga las preguntas y prepare el plan de 4 semanas | `python3 -m kit pedido` | 🤖 tu IA |
| 6 | Diagnóstico tarea por tarea (escalones AL1–AL5) | [Escalera 2028](https://inematds.github.io/futuro2028/guia/) | 🧠 tú + 🤖 IA |
| 7 | Repetir el diagnóstico dentro de 3 meses y ver si avanzaste una fase | `python3 -m kit meuano` | 🧠 tú |
| 8 | Entrenar 2027: pegar uno de los tres pedidos grandes y revisar el resultado | [`kit/TREINO-2027.es.md`](kit/TREINO-2027.es.md) | 🧠 tú + 🤖 tu IA |

## Empezar en 1 minuto

```bash
git clone https://github.com/inematds/roadmap2027 && cd roadmap2027
python3 -m kit meuano                       # 7 preguntas, responde s o n
python3 -m kit meuano --respostas sssnnnn   # lo mismo, sin hacer preguntas
python3 -m kit horizonte
python3 -m unittest discover -s tests       # 22 pruebas
```

Ejemplo de salida:

```
Você vive em: 2024  (Aprenda sobre o meu negócio.)  · nível AL2
O mundo está em dez/2026: faltam 3 passo(s) para você chegar lá.
Próximo passo (2025, "Construa para mim."): Peça a um agente de código (Claude Code ou Codex) uma ferramenta
pequena que você usaria amanhã, e confira o que ele fez.
```

## Qué incluye

| archivo | qué contiene |
|---|---|
| `kit/dados.py` | la fuente única: 7 fases con hitos fechados y sus fuentes, las preguntas, el siguiente paso, los perfiles (Consumidor, Constructor, Orquestador) y el horizonte 2027/2028/2030/2032+ |
| `python3 -m kit linha` | la línea de tiempo, con el nivel AL de cada fase |
| `python3 -m kit meuano` | las 7 preguntas → tu «año de la IA», cuántos pasos te faltan y cuál es el siguiente |
| `python3 -m kit horizonte` | por qué esta vez es diferente, la presión para automatizar y 2027, 2028, 2030 y 2032+: quién predijo qué, cuándo, qué comprobar y qué tiene ya INEMA |
| `python3 -m kit pedido` | la instrucción para pegar en Claude, ChatGPT o Gemini |
| `kit/TREINO-2027.es.md` | tres pedidos listos para entrenar 2027 ahora: un juego para jugar con amigos, un trabajo de una semana y "muestra tu trabajo" |
| `LINHA.md` | el mismo contenido en texto, con los enlaces a las fuentes (generado con `python3 -m kit markdown > LINHA.md`) |

## Cómo decide el kit tu año

- Tu año corresponde a la **última fase que ya practicas sin saltarte ninguna anterior**. Si creas sistemas (2025) pero no tienes un asistente
  con los documentos de tu trabajo (2024), te quedas en 2023 y el kit te indica qué escalón te saltaste.
- El mundo está en **diciembre de 2026** (Skydive y operadores de PC). El cálculo muestra cuántas fases te faltan para llegar hasta ahí.
- Los niveles AL proceden de la [Escalera 2028](https://github.com/inematds/futuro2028). La correspondencia entre cada año y un nivel es una interpretación de
  INEMA. 2027, 2030, 2032+, el AL6 y los perfiles son hipótesis o lecturas del INEMA. Solo 2028 incluye una previsión de terceros, con el nombre de la fuente y la fecha.

## Fuentes

Lanzamientos: OpenAI (ChatGPT, GPT-4, GPTs, GPT Store, GPT-4o, Codex, Skydive), Anthropic (MCP, Claude Code),
Wikipedia (vibe coding), TechTarget (OpenClaw). Predicción: AI Futures Project (10/11/2026).
Enlaces completos en [LINHA.md](LINHA.md).

Proyectos y cursos gratuitos: https://inema.club · Licencia MIT.