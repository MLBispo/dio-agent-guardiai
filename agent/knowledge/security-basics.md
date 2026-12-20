\# Fundamentos de Cibersegurança (GuardiAI)



Base de referência usada pelo agente para análises defensivas de código, configuração e infraestrutura de laboratório.



\## Conceitos essenciais



\- \*\*Vulnerabilidade:\*\* fraqueza em código, configuração, processo ou arquitetura que pode ser explorada (ex.: consulta SQL montada por concatenação de texto, porta administrativa exposta sem restrição).

\- \*\*Ameaça:\*\* evento, agente ou técnica capaz de explorar uma vulnerabilidade e causar dano (ex.: atacante externo tentando bypass de autenticação ou força bruta).

\- \*\*Risco:\*\* combinação entre a \*\*probabilidade\*\* de uma ameaça explorar uma vulnerabilidade e o \*\*impacto\*\* que isso causaria ao ambiente. Um bug grave em arquivo isolado tem risco diferente do mesmo bug exposto na internet.



\## Tríade CID



\- \*\*Confidencialidade:\*\* garantir que informações só sejam acessadas por quem tem autorização (afetada por vazamento de dados, senhas em texto puro ou logs expondo segredos).

\- \*\*Integridade:\*\* garantir que dados e sistemas não sejam alterados sem autorização (afetada por SQL Injection que altera registros ou falta de validação de entrada).

\- \*\*Disponibilidade:\*\* garantir que o serviço continue acessível para quem precisa usá-lo (afetada por ataques de negação de serviço, esgotamento de recursos ou ausência de backup).



\## Escala de referência para análise



\- \*\*Impacto:\*\*

&#x20; - \*Baixo:\* efeito local limitado, sem dados sensíveis.

&#x20; - \*Médio:\* exposição parcial ou interrupção restrita.

&#x20; - \*Alto:\* acesso indevido relevante, alteração de dados ou indisponibilidade importante.

&#x20; - \*Crítico:\* comprometimento total do sistema, credenciais ou dados sensíveis.

\- \*\*Probabilidade:\*\*

&#x20; - \*Baixa:\* exige acesso físico/local ou múltiplas condições difíceis.

&#x20; - \*Média:\* exige acesso parcial (rede interna ou autenticação prévia).

&#x20; - \*Alta:\* acessível remotamente com pouco esforço (serviço exposto sem proteção).

\- \*\*Severidade:\*\* sintetiza Impacto + Probabilidade para definir a ordem de correção.



\## Boas práticas defensivas



\- \*\*Consultas parametrizadas:\*\* separar instruções SQL dos dados informados pelo usuário para evitar SQL Injection.

\- \*\*Proteção de credenciais:\*\* nunca guardar senhas em texto puro (usar hash seguro com salt aleatório, como `PBKDF2`, `scrypt` ou `Argon2`) e evitar credenciais fixas no código ou em logs.

\- \*\*Menor privilégio:\*\* cada usuário, processo ou serviço deve ter apenas as permissões mínimas necessárias.

\- \*\*Defesa em profundidade:\*\* combinar camadas (firewall, autenticação forte/chaves SSH, limitação de tentativas, validação de entrada e monitoramento).

\- \*\*Validação e testes contínuos:\*\* após corrigir uma falha, testar novamente o comportamento esperado e verificar riscos residuais.

\- \*\*Logs e cópias de segurança:\*\* registrar eventos de segurança sem vazar senhas/tokens e manter backups testados.

