"""A linha do tempo 2022 → 2027: fonte única do kit (LINHA.md, guia e vídeos saem daqui).

Regras de conteúdo:
- Toda data de lançamento tem fonte primária ou cobertura conferida (campo `fonte`).
- O "ano" de cada fase é o ano do HYPE (quando virou assunto de todo mundo), não só a data do lançamento.
- Os níveis AL são da Escada 2028 (https://github.com/inematds/futuro2028). A ligação ano → nível é leitura do INEMA.
- 2027, 2032+ e AL6 são HIPÓTESE, não previsão com data. Perfis, DIFERENTE e PRESSAO são leitura do INEMA.
"""

ESCADA = {
    "AL1": "manual: você faz tudo",
    "AL2": "assistido: a IA ajuda, você faz",
    "AL3": "a IA faz e você aprova",
    "AL4": "você só confere (delegação supervisionada)",
    "AL5": "a IA cuida e chama você",
    "AL6": "a IA melhora o próprio processo (hipótese)",
}

# Os três perfis (leitura do INEMA): de quem usa o que os outros criaram a quem supervisiona sistemas que rodam sozinhos.
PERFIS = {
    "Consumidor": "usa soluções de IA criadas por outros",
    "Construtor": "cria os próprios sistemas e automatiza tarefas",
    "Orquestrador": "supervisiona e melhora sistemas que rodam sozinhos",
}

# Por que desta vez é diferente (leitura do INEMA): (o que a tecnologia fazia antes, o que a IA pode fazer agora).
DIFERENTE = [
    ("ampliava a capacidade da pessoa", "pode superar uma pessoa em algumas tarefas de raciocínio"),
    ("dependia do raciocínio humano", "pode tomar decisões do dia a dia da operação"),
    ("automatizava uma tarefa específica", "pode atuar em várias áreas ao mesmo tempo"),
    ("criava profissões novas", "pode automatizar também as profissões novas"),
    ("aumentava a produtividade de cada um", "pode assumir o processo inteiro"),
]

# A pressão para automatizar (leitura do INEMA): cada elo puxa o seguinte.
PRESSAO = [
    "a IA fica boa o bastante numa tarefa",
    "o custo de fazer essa tarefa cai",
    "empresas passam a operar com menos gente",
    "os preços delas ficam mais baixos",
    "os concorrentes são obrigados a automatizar também",
    "cai a procura por trabalho humano naquela tarefa",
    "setores inteiros se reorganizam",
]
PRESSAO_NOTA = ("O custo da IA não é só o do modelo: pôr para funcionar, supervisionar e corrigir erros entra na conta. "
                "Mesmo assim, a concorrência acelera tudo.")

ERAS = [
    {
        "id": "2022",
        "perfil": "Consumidor",
        "ano": "2022",
        "comando": "Responda para mim.",
        "verbo": "Responda",
        "hype": "ChatGPT",
        "desejo": "Conversar com a IA",
        "al": "AL2",
        "marcos": [
            ("30/11/2022", "OpenAI lança o ChatGPT", "https://openai.com/index/chatgpt/"),
        ],
        "pergunta": "Você conversa com uma IA (ChatGPT, Claude ou Gemini) pelo menos uma vez por semana?",
        "proximo": "Abra uma IA de conversa e peça uma coisa real do seu trabalho desta semana, não uma curiosidade.",
        "inema": [],
    },
    {
        "id": "2023",
        "perfil": "Consumidor",
        "ano": "2023",
        "comando": "Produza para mim.",
        "verbo": "Produza",
        "hype": "Engenharia de prompt e IA generativa",
        "desejo": "Produzir conteúdo",
        "al": "AL2",
        "marcos": [
            ("14/03/2023", "OpenAI lança o GPT-4", "https://openai.com/index/gpt-4-research/"),
            ("06/11/2023", "OpenAI anuncia os GPTs personalizados", "https://openai.com/index/introducing-gpts/"),
        ],
        "pergunta": "Você usa pedidos bem montados (com contexto, exemplo e formato) para produzir texto, imagem ou planilha do trabalho?",
        "proximo": "Monte um pedido com contexto, exemplo e formato de saída, e guarde os que funcionam numa pasta de pedidos.",
        "inema": [("Prompts 10x", "https://inematds.github.io/prompts10x/guia/")],
    },
    {
        "id": "2024",
        "perfil": "Consumidor",
        "ano": "2024",
        "comando": "Aprenda sobre o meu negócio.",
        "verbo": "Aprenda",
        "hype": "GPTs personalizados, RAG e automações",
        "desejo": "Criar assistentes especializados",
        "al": "AL2",
        "marcos": [
            ("10/01/2024", "Abre a loja de GPTs (GPT Store)", "https://openai.com/index/introducing-the-gpt-store/"),
            ("13/05/2024", "GPT-4o: a IA vê e ouve em tempo real", "https://openai.com/index/hello-gpt-4o/"),
            ("25/11/2024", "Anthropic lança o MCP, o padrão para ligar a IA às ferramentas", "https://www.anthropic.com/news/model-context-protocol"),
        ],
        "pergunta": "Você tem um assistente que já conhece os documentos do seu trabalho (um GPT, um Projeto do Claude, um NotebookLM)?",
        "proximo": "Crie um assistente com 3 a 5 documentos do seu trabalho e faça a ele as perguntas que os clientes fazem a você.",
        "inema": [("Nod, o agente pessoal da n8n", "https://inematds.github.io/nod-n8n/guia/")],
    },
    {
        "id": "2025",
        "perfil": "Construtor",
        "ano": "2025",
        "comando": "Construa para mim.",
        "verbo": "Construa",
        "hype": "Vibe coding, MCP e agentes de código",
        "desejo": "Criar sistemas sem dominar programação",
        "al": "AL3",
        "marcos": [
            ("02/02/2025", "Andrej Karpathy dá nome ao vibe coding", "https://en.wikipedia.org/wiki/Vibe_coding"),
            ("24/02/2025", "Anthropic mostra o Claude Code", "https://www.anthropic.com/news/claude-3-7-sonnet"),
            ("16/05/2025", "OpenAI lança o Codex na nuvem", "https://openai.com/index/introducing-codex/"),
        ],
        "pergunta": "Você já criou um site, sistema ou automação descrevendo o que queria em português, sem escrever o código?",
        "proximo": "Peça a um agente de código (Claude Code ou Codex) uma ferramenta pequena que você usaria amanhã, e confira o que ele fez.",
        "inema": [("Vibe Coding na Prática (curso)", "https://inematds.github.io/vibe-coding/")],
    },
    {
        "id": "2026",
        "perfil": "Orquestrador",
        "ano": "2026",
        "comando": "Trabalhe para mim.",
        "verbo": "Trabalhe",
        "hype": "OpenClaw, os 'Jarvis' e o sistema operacional de agentes",
        "desejo": "Delegar trabalho à IA",
        "al": "AL4",
        "marcos": [
            ("jan–fev/2026", "OpenClaw, agente aberto que roda na sua máquina, vira febre no GitHub",
             "https://www.techtarget.com/it-strategy/feature/OpenClaw-and-Moltbook-explained-The-latest-AI-agent-craze"),
        ],
        "pergunta": "Você tem um agente que trabalha sozinho (agendado ou num servidor) e chama você só quando precisa?",
        "proximo": "Escolha uma rotina semanal que dá para conferir (relatório, resumo, cobrança de pendência) e deixe um agente fazer, com você conferindo.",
        "inema": [("/os-agentes: monte o seu sistema de agentes", "https://inematds.github.io/os-agentes/guia/"),
                  ("Painel do seu Jarvis", "https://inematds.github.io/jarvis-painel/guia/")],
    },
    {
        "id": "dez2026",
        "perfil": "Orquestrador",
        "ano": "dez/2026",
        "comando": "Opere por mim.",
        "verbo": "Opere",
        "hype": "Skydive, Hover e os operadores de PC",
        "desejo": "Deixar a IA operar o computador",
        "al": "AL4",
        "marcos": [
            ("14/12/2026", "OpenAI lança o Skydive: a IA vê a tela, clica e digita por você",
             "https://deploymentsafety.openai.com/gpt-6-1-terra/skydive"),
            ("dez/2026", "Surgem operadores abertos e grátis, como o Hover (MIT)", "https://inematds.github.io/hover/guia/"),
        ],
        "pergunta": "Você já testou, num ambiente separado, uma IA que mexe nas telas do computador por você?",
        "proximo": "Antes de soltar um operador nos seus arquivos, teste-o numa bancada de mentira e veja o que ele faria.",
        "inema": [("Skydive ou Skynet? (bancada de teste)", "https://inematds.github.io/skydive-ou-skynet/guia/"),
                  ("Hover, o operador aberto", "https://inematds.github.io/hover/guia/")],
    },
    {
        "id": "2027",
        "perfil": "Orquestrador",
        "ano": "2027?",
        "comando": "Resolva e melhore sozinho.",
        "verbo": "Aprimore-se",
        "hype": "Sistemas autônomos e autoaperfeiçoamento (hipótese)",
        "desejo": "Delegar objetivos completos",
        "al": "AL5",
        "hipotese": True,
        "marcos": [],
        "pergunta": "Você já entrega um OBJETIVO inteiro (não uma tarefa) e a IA volta com o resultado e com o que mudaria no próprio processo?",
        "proximo": "Escreva um objetivo com o critério de pronto e as regras que a IA não pode mudar, e guarde a última palavra com você.",
        "inema": [("Controle AL6: quem decide é você", "https://inematds.github.io/controle-al6/guia/"),
                  ("Placar 2027: as previsões com data de conferir", "https://inematds.github.io/placar-ia-2027/guia/")],
    },
]

# Para onde vamos: PREVISÕES (de quem, quando) e o que o INEMA já tem para cada horizonte.
# Nada aqui é fato: cada linha diz quem previu e a data da previsão.
HORIZONTE = [
    {
        "ano": "2027",
        "titulo": "A IA começa a pesquisar a própria IA",
        "previsoes": [
            ("AI Futures Project (autores do AI 2027), 10/11/2026",
             "todos os autores passaram a ver como provável, em 2027, um pesquisador de IA sobre-humano",
             "https://inematds.github.io/relogio-2027/guia/"),
        ],
        "inema": [("Placar 2027: 10 previsões com data de conferir", "https://inematds.github.io/placar-ia-2027/guia/"),
                  ("Relógio 2027: refaça as contas e meça a sua semana", "https://inematds.github.io/relogio-2027/guia/"),
                  ("Controle AL6: a IA melhora, quem decide é você", "https://inematds.github.io/controle-al6/guia/")],
        "leitura": ("Leitura do INEMA: quanto mais saúde, segurança, infraestrutura e economia dependerem da IA, "
                    "mais caro fica desligá-la. Por isso as travas vêm antes da autonomia."),
        "voce": "Entregar objetivos com critério de pronto e manter as travas que a IA não pode mudar.",
    },
    {
        "ano": "2028",
        "titulo": "O trabalho de escritório na mira",
        "previsoes": [
            ("AI Futures Project, 10/11/2026",
             "de 35% a 65% de chance de uma IA que automatiza todo o trabalho de escritório antes de 2028",
             "https://inematds.github.io/relogio-2027/guia/"),
        ],
        "inema": [("Escada 2028: descubra o seu degrau AL1–AL5", "https://inematds.github.io/futuro2028/guia/"),
                  ("Alerta IA 2028: a IA que melhora a si mesma", "https://inematds.github.io/ia2028alerta/")],
        "leitura": ("Leitura do INEMA: as primeiras tarefas expostas são escrever código, fechar contas, analisar pedidos de seguro, "
                    "atender e vender por telefone ou chat, e revisar documentos jurídicos."),
        "conferir": "A IA virou tema central da política e da economia?",
        "voce": "Estar do lado de quem comanda a IA: cada tarefa sua um degrau acima.",
    },
    {
        "ano": "2030",
        "titulo": "As profissões de quem comanda a IA",
        "previsoes": [
            ("Bill Gates, entrevista ao Decoder (The Verge)",
             "uma transição de uns 20 anos, com IA e robôs, com ganhadores e perdedores",
             "https://inematds.github.io/revolucao-2-20/guia/"),
        ],
        "inema": [("Profissional 2030: consultor, auditor, mentor e treinador de IA", "https://inematds.github.io/profissional-2030/"),
                  ("PHA 2030: preparar pessoas e empresas para adotar IA", "https://inematds.github.io/pha2030-aula/"),
                  ("Revolução 2·20: os prazos de Gates", "https://inematds.github.io/revolucao-2-20/guia/")],
        "leitura": "Leitura do INEMA: 2030 fica no começo dessa transição, não no fim.",
        "conferir": "Como estão o emprego e os incidentes de segurança com IA?",
        "voce": "Ter um papel que a IA não ocupa sozinha: decidir, conferir, ensinar e responder pelo resultado.",
    },
    {
        "ano": "2032+",
        "titulo": "Os robôs chegam ao trabalho físico (hipótese)",
        "hipotese": True,
        "previsoes": [],
        "leitura": ("Hipótese do INEMA: depois do escritório, robôs e humanoides levam a automação a obras, campo, fábrica, "
                    "logística e até cirurgia. Vem um período de turbulência, com emprego e renda mudando antes de comida, "
                    "moradia e saúde ficarem mais baratas, e depois uma reorganização econômica que pode chegar à abundância. "
                    "Se trabalhar virar opção, a pergunta passa a ser onde cada um acha propósito."),
        "conferir": "Bens e serviços básicos já estão ficando mais baratos por causa de IA e robôs?",
        "inema": [("Robótica do Zero ao Expert (curso)", "https://inematds.github.io/robot/"),
                  ("Academia de Humanoides (HG1)", "https://inematds.github.io/HG1"),
                  ("FTH: formação em humanoides", "https://inematds.github.io/FTH/"),
                  ("VLA Mastery: IA que vê, entende e age", "https://inematds.github.io/vla-mastery/"),
                  ("Real2Sim: da foto da mesa ao gêmeo de simulação", "https://inematds.github.io/robotica-real2sim/guia/"),
                  ("SO-101: o braço robótico no simulador antes do real", "https://inematds.github.io/robotica-so101/guia/")],
        "voce": "Aprender a ensinar e supervisionar robôs: dar a tarefa, conferir no simulador e só depois soltar no mundo real.",
    },
]

ESCADA_LINK ="https://inematds.github.io/futuro2028/guia/"
REPO = "https://github.com/inematds/roadmap2027"
GUIA = "https://inematds.github.io/roadmap2027/guia/"
HOJE = "dez2026"  # onde o mundo está (20/12/2026)


def era(eid):
    for e in ERAS:
        if e["id"] == eid:
            return e
    raise KeyError(eid)


def indice(eid):
    return [e["id"] for e in ERAS].index(eid)
