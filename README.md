# Roadmap 2027 — da conversa à ação

[![Roadmap 2027: você ainda só conversa com a IA?](guia/assets/banner.jpg)](https://inematds.github.io/roadmap2027/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Você ainda só conversa com a IA? Em quatro anos ela passou de **responder** para **trabalhar e operar o computador por você**.
O Roadmap 2027 é um kit grátis do INEMA que mostra o que fizemos com a IA, ano a ano, de 2022 a dezembro de 2026,
diz **em que ano da IA você parou** e qual é o próximo passo, e mostra para onde vamos em 2027, 2028, 2030 e depois (os robôs no trabalho físico, 2032+).

| Ano | O comando da época | O que desejávamos |
|---|---|---|
| 2022 | Responda para mim. | Conversar com a IA |
| 2023 | Produza para mim. | Produzir conteúdo |
| 2024 | Aprenda sobre o meu negócio. | Criar assistentes especializados |
| 2025 | Construa para mim. | Criar sistemas sem dominar programação |
| 2026 | Trabalhe para mim. | Delegar trabalho à IA |
| dez/2026 | Opere por mim. | Deixar a IA operar o computador |
| 2027? | Resolva e melhore sozinho. | Delegar objetivos completos (hipótese) |

Cada fase tem data e fonte em [LINHA.md](LINHA.md). O ano é o ano do hype, quando virou assunto de todo mundo.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/roadmap2027/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=o1Z4W34C-PM

🎬 Vídeo: https://www.youtube.com/watch?v=ELQGlqniQbE

🎬 Vídeo: https://www.youtube.com/watch?v=metjnua1Ieg

🎬 Vídeo: https://www.youtube.com/watch?v=PewGsno91Ec

🎬 Vídeo: https://www.youtube.com/watch?v=sK8ug6J_e2s

## 🛠️ Construir do zero

Da pasta vazia ao kit funcionando, com os prompts para o Claude Code ou o Codex: **[PLAYBOOK.md](PLAYBOOK.md)**.

## Quanto custa

O guia, o teste das 7 perguntas e o kit são gratuitos, sem cadastro. Só entra custo se você colar os pedidos numa IA: aí vale o limite do plano que você já usa. O kit não cobra por uso. Para planos de IA, confira o preço no site oficial.

- **🧠 IA:** Faz as 7 perguntas na conversa, monta o plano de 4 semanas e executa os pedidos do Treino 2027. Gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O teste das 7 perguntas, a linha do tempo e as previsões rodam na página ou no terminal, sem gastar IA.

## O que vem no kit

Este kit serve para você descobrir em que ano da IA parou, saber qual é o seu próximo passo e ver o que se prevê para 2027, 2028, 2030 e depois. Para isso, você recebe:

**As peças principais**

- **[Teste das 7 perguntas](kit/roadmap.py)**: mostra o seu ano da IA, quantos passos faltam até dezembro de 2026 e qual é o próximo, com projetos do INEMA para começar.
- **[Linha do tempo da IA](LINHA.md)**: mostra o que se pedia à IA em cada fase, de 2022 a dezembro de 2026, com datas e fontes, e a hipótese para 2027.
- **[Para onde vamos](kit/dados.py)**: separa previsões de terceiros, com autor e data, das leituras e hipóteses do INEMA para 2027, 2028, 2030 e 2032+.
- **[Pedido para a sua IA](kit/roadmap.py)**: pede que a sua IA faça as 7 perguntas, diga o seu ano e monte um plano de 4 semanas para subir uma fase.
- **[Treino 2027](kit/TREINO-2027.md)**: traz três pedidos para colar na IA: criar um jogo com amigos, planejar um trabalho longo e mostrar o que ela fez.

**O que vem junto**

- **[Manual para construir do zero](PLAYBOOK.md)**: ensina a refazer o kit desde a pasta vazia, com pedidos prontos para a IA que programa e uma conferência em cada passo.
- **[Testes automáticos](tests/test_kit.py)**: conferem se as fases estão em ordem, se cada marco tem data e link de fonte e se a conta do seu ano sai certa.
- **[Relatório e mapa do INEMA](natal2026/)**: reúnem, em dois PDFs em português, o que o INEMA construiu em 2026 e o que propõe para 2027, como plano e não garantia.
- **[Treino 2027 em três idiomas](kit/)**: traz os mesmos três pedidos do Treino 2027 em português, inglês e espanhol, um arquivo para cada idioma.
- **[Imagens do projeto](media/)**: ilustram a passagem da conversa à ação, com uma curva de 2022 a 2027 e uma mão robótica na tecla de executar.

## O processo, do início ao fim

| passo | o quê | comando | quem |
|---|---|---|---|
| 1 | Ver a linha do tempo 2022 → 2027 | `python3 -m kit linha` | 🧠 você |
| 2 | Responder as 7 perguntas e ver em que ano da IA você vive | `python3 -m kit meuano` | 🧠 você + ⚙️ kit |
| 3 | Fazer o próximo passo indicado (e o projeto INEMA daquela fase) | o link que o kit mostra | 🧠 você |
| 4 | Ver para onde vamos: 2027, 2028, 2030 e 2032+, com o que conferir em cada data | `python3 -m kit horizonte` | 🧠 você |
| 5 | Sem terminal? Colar o pedido na sua IA, que faz as perguntas e o plano de 4 semanas | `python3 -m kit pedido` | 🤖 sua IA |
| 6 | Diagnóstico tarefa por tarefa (degraus AL1–AL5) | [Escada 2028](https://inematds.github.io/futuro2028/guia/) | 🧠 você + 🤖 IA |
| 7 | Refazer daqui a 3 meses e ver se subiu uma fase | `python3 -m kit meuano` | 🧠 você |
| 8 | Treinar 2027: colar um dos três pedidos grandes e conferir o resultado | [`kit/TREINO-2027.md`](kit/TREINO-2027.md) | 🧠 você + 🤖 sua IA |

## Começar em 1 minuto

```bash
git clone https://github.com/inematds/roadmap2027 && cd roadmap2027
python3 -m kit meuano                       # 7 perguntas, responda s ou n
python3 -m kit meuano --respostas sssnnnn   # o mesmo, sem perguntar
python3 -m kit horizonte
python3 -m unittest discover -s tests       # 22 testes
```

Saída de exemplo:

```
Você vive em: 2024  (Aprenda sobre o meu negócio.)  · nível AL2
O mundo está em dez/2026: faltam 3 passo(s) para você chegar lá.
Próximo passo (2025, "Construa para mim."): Peça a um agente de código (Claude Code ou Codex) uma ferramenta
pequena que você usaria amanhã, e confira o que ele fez.
```

## O que tem dentro

| arquivo | o quê |
|---|---|
| `kit/dados.py` | a fonte única: 7 fases com marcos datados e fonte, as perguntas, o próximo passo, os perfis (Consumidor, Construtor, Orquestrador) e o horizonte 2027/2028/2030/2032+ |
| `python3 -m kit linha` | a linha do tempo, com o nível AL de cada fase |
| `python3 -m kit meuano` | as 7 perguntas → o seu "ano da IA", quantos passos faltam e o próximo |
| `python3 -m kit horizonte` | por que desta vez é diferente, a pressão para automatizar e 2027, 2028, 2030 e 2032+: quem previu o quê, quando, o que conferir e o que o INEMA já tem |
| `python3 -m kit pedido` | o pedido para colar no Claude, ChatGPT ou Gemini |
| `kit/TREINO-2027.md` | três pedidos prontos para treinar 2027 agora: um jogo para jogar com os amigos, um trabalho de uma semana e "mostre o seu trabalho" |
| `LINHA.md` | o mesmo conteúdo em texto, com os links das fontes (gerado: `python3 -m kit markdown > LINHA.md`) |

## Como o kit decide o seu ano

- O seu ano é a **última fase em sequência** que você já faz. Quem cria sistemas (2025) mas não tem um assistente
  com os documentos do trabalho (2024) fica em 2023, e o kit avisa o degrau que você pulou.
- O mundo está em **dezembro de 2026** (Skydive e operadores de PC). A conta mostra quantas fases faltam até lá.
- Os níveis AL são da [Escada 2028](https://github.com/inematds/futuro2028). Ligar cada ano a um nível é leitura do
  INEMA. 2027, 2030, 2032+, o AL6 e os perfis são hipótese ou leitura do INEMA; só 2028 traz previsão de terceiros, com nome e data.

## Fonte

Lançamentos: OpenAI (ChatGPT, GPT-4, GPTs, GPT Store, GPT-4o, Codex, Skydive), Anthropic (MCP, Claude Code),
Wikipedia (vibe coding), TechTarget (OpenClaw). Previsão: AI Futures Project (10/11/2026).
Links completos em [LINHA.md](LINHA.md).

Projetos e cursos gratuitos: https://inema.club · Licença MIT.
