# GuardiAI — Evolução do DIO Agent para Cibersegurança (AppSec)

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como mentor de cibersegurança defensiva, análise de vulnerabilidades e boas práticas em código e infraestrutura de laboratório.

Projeto desenvolvido para o Desafio de Projeto da [DIO](https://dio.me). Toda a especialização foi feita **apenas com arquivos em Markdown** (sem treinamento de modelo), executada localmente no harness **Hermes Agent**.

---

## Especialização aplicada e por quê

Em cenários de segurança, respostas genéricas que despejam comandos ou classificações sem entender o ambiente costumam gerar erros e falsos alertas. A especialização **GuardiAI** orienta o agente a:

1. **Coletar contexto antes de agir** (escopo local vs. exposto à rede, tecnologia, tipo de dado e acessos).
2. **Avaliar risco com critérios claros**, separando **Impacto**, **Probabilidade** e **Severidade**, além dos efeitos na **tríade CID** (Confidencialidade, Integridade e Disponibilidade).
3. **Manter rigor defensivo e técnico**, citando referências como MITRE ATT&CK apenas quando o cenário realmente se encaixa e apontando riscos residuais.

---

## Arquivos criados e alterados

| Arquivo / Pasta | Ação | Finalidade |
| :--- | :--- | :--- |
| `skills/vulnerability-analysis/SKILL.md` | Criado | Roteiro defensivo passo a passo (`name` e `description`) seguido pelo agente em análises de vulnerabilidade |
| `skills/vulnerability-analysis/README.md` | Criado | Explicação da skill, motivo da criação e exemplo de uso |
| `agent/knowledge/security-basics.md` | Criado | Base de conhecimento com vulnerabilidade, ameaça, risco, tríade CID, escalas de avaliação e boas práticas defensivas |
| `agent/persona.md` | Alterado | Adicionada a seção **Especialização GuardiAI (AppSec e Segurança Defensiva)** |
| `AGENTS.md` | Alterado | Referência ao `security-basics.md` em **Base de conhecimento** e nova linha da skill em **Skills** |
| `app.py` | Criado e corrigido | Script local de laboratório (dados fictícios) com login em SQLite vulnerável a SQL Injection, analisado e mitigado com consulta parametrizada |
| `evidencias/` | Criado | Capturas de tela dos testes e validações no Hermes Agent |
| `README.md` | Alterado | Documentação do projeto evoluído, execução, melhoria aplicada e evidências |

---

## Skills do agente

| Skill | Para que serve | Experimente pedir |
| :--- | :--- | :--- |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [**Análise de vulnerabilidades (GuardiAI)**](skills/vulnerability-analysis/SKILL.md) | Analisa falhas em código, configuração ou laboratório, avalia risco e orienta correção defensiva | "Tenho um servidor Ubuntu de laboratório exposto na internet. Como avaliar o risco?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md).

---

## Melhoria escolhida: Ficha de Análise padronizada

A skill `vulnerability-analysis` define um formato padronizado de **Ficha de Análise** com os mesmos campos em todos os casos (**Ativo / Escopo**, **Vulnerabilidade principal**, **Tríade CID afetada**, **Referência**, **Impacto**, **Probabilidade**, **Severidade** e **Prioridade de correção**), permitindo comparar falhas de código, servidor e configuração lado a lado.

### Observação prática dos testes

Nos testes realizados com o modelo gratuito `welcome` no Hermes Agent (`v1.0.8`):

- **Cenário `app.py` (código local):** o agente identificou SQL Injection e problemas adicionais (log de depuração imprimindo a consulta com a senha, senhas em texto puro, credenciais fictícias fixadas no código e senha visível na tela). Aplicou consulta parametrizada (`app.py:58-61`), hash `PBKDF2` com salt aleatório, comparação com `hmac.compare_digest` e entrada de senha sem exibição na tela, ressaltando que `MITRE ATT&CK T1190` exige exposição à rede e não se aplica diretamente a um script local. Na nova varredura, confirmou a mitigação (`app.py:43-46` e `app.py:58-61`) e apontou riscos residuais (credenciais de demonstração em `app.py:11-15`, diferença de tempo no cálculo do hash e ausência de *rate limiting* caso fosse exposto em rede).
- **Cenário Ubuntu LTS com SSH exposto (laboratório):** no primeiro turno, o agente evitou dar nota final de risco sem contexto e perguntou se o SSH aceitava senha ou apenas chaves (embora tenha antecipado 4 cuidados imediatos de contenção). Após receber o contexto, separou `CID`, `Probabilidade` (`alta`), `Impacto` (`médio`), `Severidade` (`alta`) e `Prioridade` (`imediata`), orientando checar logs (`journalctl -u ssh` e `last -ai`), configurar chave SSH (`ssh-copy-id`), restringir TCP 22 (IPv4 e IPv6) e aplicar endurecimento em `/etc/ssh/sshd_config.d/00-hardening.conf` com validação via `sudo sshd -t` e `sudo sshd -T` antes de `sudo systemctl reload ssh`.
- **Pontos de evolução observados:** mesmo com a tabela definida na skill, o modelo exibiu os campos em texto corrido no terminal; além disso, na checagem com `sudo sshd -T`, sugeriu validar os valores `yes, no, no, no` "nessa ordem" — na prática, o ideal é conferir o **nome de cada diretiva** junto ao valor retornado. Reforçar essas instruções no início da skill é uma melhoria futura natural.

---

## Como rodar o agente no Hermes

Pré-requisitos: **Windows 10/11**, PowerShell (ou terminal integrado) e **Hermes Agent** instalado (consulte a [documentação oficial](https://hermes-agent.nousresearch.com/docs)).

1. Baixe ou clone este repositório.
2. Abra o terminal **diretamente na pasta do projeto** (a mesma onde fica o `AGENTS.md`).
3. Execute:
   ```powershell
   hermes
   ```
4. Converse normalmente em português. Exemplos de prompt:
   - `"Revise o arquivo app.py deste laboratório em busca de vulnerabilidades e explique como corrigir."`
   - `"Tenho um servidor Ubuntu de laboratório exposto na internet e acho que a porta SSH está aberta para todos. O que eu devo fazer agora?"`

> **Importante:** iniciar o `hermes` fora da pasta do projeto impede o carregamento automático do `AGENTS.md`, da persona, da base de conhecimento e das skills locais.

---

## Estrutura do repositório

```text
dio-agent-guardiai/
├── README.md                              Este guia
├── AGENTS.md                              Definição do agente (lida pelo harness)
├── CLAUDE.md                              Atalho para o Claude Code
├── .gitignore                             Arquivos ignorados pelo Git
├── app.py                                 Script local de laboratório (corrigido)
├── agent/
│   ├── persona.md                         Personalidade do agente + especialização GuardiAI
│   └── knowledge/
│       ├── dio-platform.md                Contexto sobre a plataforma DIO
│       ├── learning-experiences.md        Experiências educacionais da DIO
│       └── security-basics.md             Fundamentos de cibersegurança defensiva
├── skills/
│   ├── README.md                          Como funcionam e como criar skills
│   ├── vulnerability-analysis/            Nova skill GuardiAI (SKILL.md e README.md)
│   └── ...                                6 skills originais do DIO Agent
├── docs/
│   ├── glossary.md                        Glossário de termos
│   └── youcom-mcp.md                      Como conectar a busca do You.com
└── evidencias/                            Prints das análises e testes no Hermes
```

---

## Evidências

As capturas de tela da evolução e dos testes estão na pasta [`evidencias/`](evidencias/):

### 0. Ambiente Hermes Agent
![Banner inicial do Hermes Agent](evidencias/00-hermes-banner.png)

### 1. DIO Agent carregado no Hermes
![DIO Agent reconhecido no Hermes](evidencias/01-hermes-dio-agent.png)

### 2. Análise do `app.py` e ressalva sobre MITRE ATT&CK (`T1190`)
![Análise inicial do app.py](evidencias/02-app-py-analise-mitre.png)

### 3. Nova varredura do `app.py` (SQL Injection mitigada e riscos residuais)
![Revisão do app.py corrigido](evidencias/03-app-py-revisao-mitigada.png)

### 4. Teste 1 — Cenário Ubuntu SSH (pergunta de contexto antes da classificação)
![Pergunta de contexto no cenário SSH](evidencias/04-guardiai-contexto-ssh.png)

### 5. Teste 2 — Análise de risco e hardening de SSH (parte 1)
![Análise de risco do servidor Ubuntu - parte 1](evidencias/05-guardiai-analise-ssh-parte1.png)

### 6. Teste 2 — Hardening de SSH e validação (parte 2)
![Hardening e validação SSH - parte 2](evidencias/06-guardiai-analise-ssh-parte2.png)

---

## Aviso de escopo

Todos os testes e exemplos deste repositório utilizam **exclusivamente código fictício e cenários de laboratório próprio**, com finalidade educacional e defensiva.