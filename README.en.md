# Roadmap 2027 — from conversation to action

[![Roadmap 2027: Are you still just chatting with AI?](guia/assets/banner-en.jpg)](https://inematds.github.io/roadmap2027/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Are you still just chatting with AI? In four years, it went from **answering questions** to **doing work and operating a computer for you**.
Roadmap 2027 is a free kit from INEMA that shows what we did with AI each year from 2022 to December 2026,
tells you **which year of AI you stopped at** and what to do next, and looks ahead to 2027, 2028, 2030, and beyond (robots doing physical work, 2032+).

| Year | The command of the time | What we wanted |
|---|---|---|
| 2022 | Answer me. | Chat with AI |
| 2023 | Produce for me. | Create content |
| 2024 | Learn about my business. | Create specialized assistants |
| 2025 | Build for me. | Build systems without mastering programming |
| 2026 | Work for me. | Delegate work to AI |
| Dec 2026 | Operate it for me. | Let AI operate the computer |
| 2027? | Solve problems and improve on your own. | Delegate entire objectives (hypothesis) |

Each phase has a date and a source in [LINHA.md](LINHA.md). The year reflects when it became a topic of widespread discussion.

## 📖 User guide

Read the full guide, including the overview and step-by-step instructions, at **https://inematds.github.io/roadmap2027/guia/en/**

🎬 Video: https://www.youtube.com/watch?v=o1Z4W34C-PM

🎬 Video: https://www.youtube.com/watch?v=ELQGlqniQbE

🎬 Video: https://www.youtube.com/watch?v=metjnua1Ieg

🎬 Video: https://www.youtube.com/watch?v=PewGsno91Ec

🎬 Video: https://www.youtube.com/watch?v=sK8ug6J_e2s

## 🛠️ Build from scratch

Go from an empty folder to a working kit with the Claude Code or Codex prompts in **[PLAYBOOK.md](PLAYBOOK.md)**.

## How much it costs

The guide, the 7-question test, and the kit are free, with no sign-up. The only cost comes if you paste the prompts into an AI: then your current plan's limit applies. The kit doesn't charge for usage. For AI plans, check the pricing on the official website.

- **🧠 AI:** Asks the 7 questions in the chat, builds your 4-week plan, and runs the 2027 Training prompts. Uses your plan's limit.
- **⚙️ Software, no AI:** The 7-question test, the timeline, and the forecasts run on the page or in the terminal, without using any AI.

## What’s in the kit

This kit helps you find out which “AI year” you stopped at, learn what your next step is, and see what’s forecast for 2027, 2028, 2030, and beyond. Here’s what you get:

**The main pieces**

- **[7-Question Test](kit/roadmap.py)**: shows your “AI year,” how many stages you have left to reach December 2026, and which one comes next, with INEMA projects to get you started.
- **[AI Timeline (in Portuguese)](LINHA.md)**: shows what people asked AI to do at each stage, from 2022 to December 2026, with dates and sources, plus the possibility for 2027.
- **[Where We're Headed](kit/dados.py)**: separates third-party forecasts, with author and date, from INEMA's own readings and hypotheses for 2027, 2028, 2030, and 2032+.
- **[Prompt for Your AI](kit/roadmap.py)**: asks your AI to go through the 7 questions, tell you your year, and make a 4-week plan to help you move up one stage.
- **[2027 Training](kit/TREINO-2027.en.md)**: includes three prompts to paste into your AI: create a game with friends, plan a long project, and show what it did.

**What comes with it**

- **[Build-from-Scratch Manual (in Portuguese)](PLAYBOOK.md)**: teaches you to rebuild the kit starting from an empty folder, with ready-made prompts for your coding AI and a check at every step.
- **[Automated Tests](tests/test_kit.py)**: check that the stages are in order, that every milestone has a date and a source link, and that your year is calculated correctly.
- **[INEMA Report and Map](natal2026/)**: bring together, in two PDFs in Portuguese, what INEMA built in 2026 and what it proposes for 2027, as a plan and not a guarantee.
- **[2027 Training in Three Languages](kit/)**: includes the same three 2027 Training prompts in Portuguese, English, and Spanish, with one file for each language.
- **[Project Images](media/)**: illustrate the shift from conversation to action, with a curve from 2022 to 2027 and a robotic hand on the run key.

## The process from start to finish

| Step | What to do | Command | Who |
|---|---|---|---|
| 1 | View the 2022 → 2027 timeline | `python3 -m kit linha` | 🧠 You |
| 2 | Answer the 7 questions to find out which year of AI you’re in | `python3 -m kit meuano` | 🧠 You + ⚙️ kit |
| 3 | Take the suggested next step and try the INEMA project for that phase | The link shown by the kit | 🧠 You |
| 4 | See where we’re headed in 2027, 2028, 2030, and 2032+, and what to check at each date | `python3 -m kit horizonte` | 🧠 You |
| 5 | If you don’t have a terminal, paste the prompt into your AI. It will ask the questions and create a 4-week plan | `python3 -m kit pedido` | 🤖 Your AI |
| 6 | Assess your tasks one by one using levels AL1–AL5 | [Escada 2028](https://inematds.github.io/futuro2028/guia/) | 🧠 You + 🤖 AI |
| 7 | Take the assessment again in 3 months to see if you’ve moved up a phase | `python3 -m kit meuano` | 🧠 You |
| 8 | Train for 2027: paste one of the three big prompts and check the result | [`kit/TREINO-2027.en.md`](kit/TREINO-2027.en.md) | 🧠 You + 🤖 your AI |

## Get started in 1 minute

```bash
git clone https://github.com/inematds/roadmap2027 && cd roadmap2027
python3 -m kit meuano                       # 7 questions, answer s or n
python3 -m kit meuano --respostas sssnnnn   # same assessment with answers supplied upfront
python3 -m kit horizonte
python3 -m unittest discover -s tests       # 22 tests
```

Example output

```
Você vive em: 2024  (Aprenda sobre o meu negócio.)  · nível AL2
O mundo está em dez/2026: faltam 3 passo(s) para você chegar lá.
Próximo passo (2025, "Construa para mim."): Peça a um agente de código (Claude Code ou Codex) uma ferramenta
pequena que você usaria amanhã, e confira o que ele fez.
```

## What’s inside

| File or command | What it contains or does |
|---|---|
| `kit/dados.py` | The single source for the 7 phases, their dated milestones and sources, the questions, the next steps, the profiles (Consumer, Builder, Orchestrator), and the outlook for 2027, 2028, 2030, and 2032+ |
| `python3 -m kit linha` | Shows the timeline and the AL level for each phase |
| `python3 -m kit meuano` | Asks 7 questions and tells you your “AI year,” how many steps remain, and what to do next |
| `python3 -m kit horizonte` | Shows why this time is different, the pressure to automate, and who predicted what for 2027, 2028, 2030, and 2032+, when, what to check, and what INEMA already has |
| `python3 -m kit pedido` | Gives you a prompt to paste into Claude, ChatGPT, or Gemini |
| `kit/TREINO-2027.en.md` | three ready-made prompts to practice for 2027 now: a game to play with friends, a week of work, and "show your work" |
| `LINHA.md` | The same content in text form, with source links. Generate it with `python3 -m kit markdown > LINHA.md` |

## How the kit determines your year

- Your year is the **last consecutive phase** you’ve reached in practice. If you build systems (2025) but don’t have an assistant
  that uses your work documents (2024), you’re in 2023. The kit tells you which step you skipped.
- The world is at **December 2026** (Skydive and AI agents that operate PCs). The kit counts how many phases you have left to get there.
- The AL levels come from [Escada 2028](https://github.com/inematds/futuro2028). INEMA mapped each year to a level.
  2027, 2030, 2032+, AL6, and the profiles are INEMA’s hypotheses or readings. Only 2028 includes a third-party forecast, with the source’s name and the date.

## Sources

Launches and milestones are documented by OpenAI (ChatGPT, GPT-4, GPTs, GPT Store, GPT-4o, Codex, Skydive), Anthropic (MCP, Claude Code),
Wikipedia (vibe coding), and TechTarget (OpenClaw). The forecast comes from the AI Futures Project (November 10, 2026).
All source links are in [LINHA.md](LINHA.md).

Find free projects and courses at https://inema.club · MIT License.