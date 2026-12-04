<!--
  README do perfil do Diogo Barros, no estilo de uma área de trabalho do macOS.
  As imagens de assets/ saem dos scripts de scripts/ (só Python, sem dependências):
    desktop.py        desenha a cena do topo, clara e escura (rode depois de mudar os textos)
    botoes.py         desenha os botões de contato
    contribuicoes.py  busca as contribuições pela API do GitHub
    grafico.py        desenha o gráfico de contribuições
    gerar_tudo.py     roda os três desenhos de uma vez
  O gráfico é atualizado todo dia pelo workflow .github/workflows/atualizar-grafico.yml.
  Testes: python3 -m unittest discover -s tests
-->
<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/desktop-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/desktop-light.svg" />
  <img src="./assets/desktop-light.svg" width="860" alt="Área de trabalho do macOS: um terminal mostra o Apollo atendendo um interfone e ligando para o morador; a janela Sobre o Diogo diz Backend e Agentes de IA, disponível para projetos; uma Crew de agentes analisa uma reunião comercial e destaca dor, objeção e oportunidade com a citação original" />
</picture>

## Diogo Barros

**Backend & Agentes de IA · Node.js, Python, PHP**

<sub>Backend developer from Brazil building AI agents that do real work: answering phone calls, reading sales meetings and talking to customers.</sub>

<a href="https://www.linkedin.com/in/dbarroos"><img src="./assets/botoes/linkedin.svg" alt="LinkedIn" /></a>
<a href="mailto:diogofbarros@icloud.com"><img src="./assets/botoes/email.svg" alt="E-mail" /></a>

</div>

## Sobre mim

Sou desenvolvedor backend. Por anos meu dia a dia foi Node.js e PHP: APIs, bancos de dados, sistemas internos. Hoje uso essa base para outra coisa: colocar agentes de IA dentro de processos reais de empresas, onde eles atendem, analisam e decidem, e não só respondem perguntas num chat.

Meus agentes atendem interfone, ligam para morador, leem reuniões de vendas e devolvem o que importa com a frase original de quem falou, atendem clientes no Telegram e registram gastos por mensagem. No dia a dia trabalho com CrewAI, Claude (API, Agent SDK e Claude Code), MCP e modelos rodando no OpenRouter, sempre medindo latência e custo, porque um agente lento ou caro não sobrevive em produção.

## O que eu construo para você

- **Agentes de voz e telefonia** que atendem ligações, entendem o que a pessoa quer e resolvem sem um humano no meio, com respostas em menos de meio segundo.
- **Agentes que leem documentos e reuniões** e transformam horas de conversa em dores, objeções, oportunidades e próximos passos, sempre com a citação original para você conferir.
- **Atendentes no Telegram ou WhatsApp** com uma base de conhecimento que você mesmo edita, sem precisar chamar um dev a cada mudança.
- **Automações e assistentes com Claude e MCP** ligados às ferramentas que o seu time já usa.

## Projetos em destaque

- **Apollo** · Portaria por voz para condomínios. Quando alguém toca o interfone, o Apollo atende, descobre se é entrega, visita ou prestador, valida o apartamento, liga para o morador e devolve a resposta para quem está na portaria. São cinco agentes, com cancelamento de eco e ruído, resposta em cerca de 0,4 s e um painel com conversas, gravações, custos e o comportamento de cada agente. <sub>Stack: Python, CrewAI, Asterisk (ARI), OpenRouter, speech-to-text e text-to-speech, WebRTC Audio Processing, Silero VAD</sub>
- **Talos** · ERP de análise de reuniões comerciais. As transcrições passam por uma Crew de agentes, e o painel mostra problemas, medos, expectativas, oportunidades, perfil de cliente ideal e a qualidade da condução de cada vendedor, sempre com a citação original. <sub>Stack: Node.js, agentes de IA via OpenRouter</sub>
- **Wall-e** · Atendente no Telegram com Claude. Tudo o que ele sabe sobre a empresa fica num arquivo Markdown; quem edita o arquivo muda o atendimento na mensagem seguinte, sem reiniciar nada. <sub>Stack: Node.js, API do Claude, Telegram Bot API</sub>
- **Nids** · Painel de câmbio, cripto, bolsa e notícias com quatro corretores simulados, cada um com um perfil de risco. Eles operam com dados reais de mercado, explicam por que compraram o que compraram e aprendem com o resultado de cada dia. <sub>Stack: Node.js, dados públicos de mercado</sub>
- **Bufunfai** · Controle financeiro pessoal: receitas, despesas, contas fixas, limites e metas, com painel web e registro por mensagem no Telegram, interpretado pelo Claude. <sub>Stack: TypeScript, Node.js, SQLite, API do Claude, Telegram Bot API</sub>

Também contribuo com o [Whis](https://github.com/bielvelozo/whis), um assistente pessoal com Claude Agent SDK, MCP e memória num vault do Obsidian.

## Stack

**Domino:** Node.js, JavaScript, TypeScript, PHP, Python, MySQL, SQLite e Git.

**Agentes e IA:** CrewAI, API do Claude, Claude Agent SDK, MCP, OpenRouter, speech-to-text e text-to-speech.

**Telefonia e mensagens:** Asterisk (ARI), Telegram Bot API.

**IA no dia a dia:** Claude Code.

## Bora conversar?

Tem um processo que um agente poderia fazer? Atendimento, triagem, análise de reuniões, ligações? **Me chama** e eu te digo, sem compromisso, se dá para automatizar e quanto custaria para rodar.

<a href="https://www.linkedin.com/in/dbarroos">LinkedIn</a> · <a href="mailto:diogofbarros@icloud.com">diogofbarros@icloud.com</a>

<div align="center">

<br />

<!-- gráfico de contribuições, atualizado pelo workflow diário -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/contrib-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/contrib-light.svg" />
  <img src="./assets/contrib-light.svg" width="860" alt="Gráfico de contribuições no GitHub nos últimos 12 meses, com o total e o dia da semana mais ativo" />
</picture>

</div>
