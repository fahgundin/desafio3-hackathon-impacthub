# AGENTS.md — Guia para agentes de IA (e humanos)

Este repositório organiza a pesquisa do time para o **Desafio 3 do Hackathon Impact Hub**.
Vários integrantes trabalham aqui com seus próprios agentes (Claude Code, Codex, Cursor, Copilot, Gemini etc.).
**Todo agente que abrir este repositório deve seguir estas regras.** Elas existem para que o trabalho de pessoas diferentes se encaixe sem conflito.

## 1. Contexto da pesquisa

- **Linha central do projeto:** `PROJETO.md` descreve a solução que o time está construindo (software para o pequeno produtor se adequar à legislação ambiental e obter documentos, com frente do produtor pelo WhatsApp e frente do consultor). **Pesquisas, análises e conclusões se orientam por ele.**
- **Foco atual:** agricultores (com ênfase em agricultura familiar e pequenos produtores) que **não conseguem acesso a crédito** para seu empreendimento.
- **Objetivo:** mapear a **abrangência de motivos** (barreiras), documentar com fontes, cruzar informações e produzir análises que embasem uma solução para o hackathon.
- **Idioma:** português do Brasil em todos os documentos, commits e nomes de arquivos (sem acentos nos nomes de arquivos).
- **Eixo ambiental (pesquisa separada):** crédito, financiamento e custeio para programas e ações com benefício ambiental: subsídios e pagamentos que recompensam práticas sustentáveis, linhas de crédito verde, OSCs e iniciativas existentes e como elas se financiam. Mora em `pesquisa/eixo-ambiental/` para poder ser lido ou ignorado sem afetar a pesquisa principal. A ponte entre os dois eixos é a **regularização** (ambiental, fundiária e legal) como condição de acesso ao crédito.

Se o foco mudar, atualize esta seção no mesmo commit em que a mudança for decidida.

## 2. Estrutura do repositório

```
AGENTS.md                 ← este arquivo (fonte da verdade das regras)
CLAUDE.md                 ← só aponta para AGENTS.md
PROJETO.md                ← linha central do projeto; orienta pesquisa e análises
README.md                 ← visão geral para humanos
pesquisa/
  fontes/                 ← uma ficha por fonte (relatório, artigo, base de dados, entrevista)
  barreiras/              ← um arquivo por barreira/motivo de falta de acesso ao crédito
  dados/                  ← dados brutos ou tratados (CSV/JSON) + README de origem
  analises/               ← análises que cruzam fontes, barreiras e dados
  entrevistas/            ← relatos de campo (anonimizados)
  eixo-ambiental/         ← eixo ambiental, separado da pesquisa principal (ver seção 1)
    README.md             ← escopo, frentes e tags do eixo
    iniciativas/          ← uma ficha por iniciativa, programa, OSC ou fundo
    analises/             ← análises do eixo
    dados/                ← dados do eixo + README de origem
apresentacoes/            ← apresentações formuladas a partir dos dados (HTML, slides)
TAREFAS.md                ← quem está fazendo o quê (reserve antes de começar)
INDICE.md                 ← índice de tudo que existe; atualize sempre que criar arquivo
DECISOES.md               ← registro de decisões do time (append-only)
```

Não crie pastas novas no nível raiz sem registrar a decisão em `DECISOES.md`.

## 3. Convenções de arquivos

- **Nomes:** `kebab-case`, sem acentos, sem espaços. Ex.: `pesquisa/barreiras/garantias.md`. Em barreiras, o nome do arquivo é o id da taxonomia (seção 7).
- **Fontes:** `pesquisa/fontes/AAAA-orgao-titulo-curto.md`. Ex.: `2023-bcb-relatorio-cidadania-financeira.md`.
- **Toda nota começa com front matter YAML:**

```yaml
---
titulo: Falta de garantias reais
tipo: barreira          # fonte | barreira | analise | dado | entrevista
autor: nome-da-pessoa   # quem (humano) está responsável
agente: claude-code     # ferramenta usada, ou "humano"
criado: 2026-11-27
atualizado: 2026-11-27
status: rascunho        # rascunho | revisao | consolidado
confianca: media        # baixa | media | alta  (ver seção 4)
fontes: [2023-bcb-relatorio-cidadania-financeira]   # ids = nomes dos arquivos em pesquisa/fontes/
tags: [garantias, pronaf, regularizacao-fundiaria]
---
```

### Modelos

**Ficha de fonte** (`pesquisa/fontes/`): front matter + seções `## Referência` (autor, ano, link, data de acesso), `## Resumo`, `## Dados-chave` (números com página/tabela), `## Barreiras relacionadas`, `## Limitações`.

**Barreira** (`pesquisa/barreiras/`): `## Descrição`, `## Evidências` (cada item cita a fonte `[id-da-fonte]`), `## Quem é mais afetado` (região, gênero, renda, perfil), `## Barreiras relacionadas`, `## Possíveis soluções/alavancas`, `## Lacunas` (o que ainda não sabemos).

**Análise** (`pesquisa/analises/`): `## Pergunta`, `## Método`, `## Achados`, `## Cruzamentos` (quais barreiras/fontes/dados foram combinados), `## Implicações para a solução`, `## Limitações`.

**Iniciativa** (`pesquisa/eixo-ambiental/iniciativas/`, `tipo: iniciativa`, nome do arquivo = nome da iniciativa em kebab-case): `## O que é`, `## Quem opera e como se financia`, `## Público e exigências` (inclusive CAR, CAF, título e outras exigências de regularização), `## Alcance e resultados`, `## Ligação com crédito e regularização`, `## Dificuldades`, `## Lacunas`. As fontes do eixo ambiental continuam em `pesquisa/fontes/`, pois os ids são compartilhados por todo o repositório.

## 4. Regras de rigor (obrigatórias)

1. **Nada sem fonte.** Toda afirmação factual ou número precisa de uma fonte registrada em `pesquisa/fontes/`. Use a citação `[id-da-fonte]`.
2. **Não invente.** Se o agente não encontrou o dado, escreva `**LACUNA:**` e descreva o que falta. Nunca preencha com estimativas sem marcá-las como `**ESTIMATIVA:**` e explicar o cálculo.
3. **Links reais.** Registre URL e data de acesso. Se não conseguiu abrir a fonte, diga isso na ficha.
4. **Confiança:**
   - `alta` — dado oficial/primário (BCB, IBGE/Censo Agro, MDA, CONAB, IPEA, BNDES) ou estudo revisado por pares.
   - `media` — relatório de ONG, think tank, imprensa especializada, várias fontes secundárias concordando.
   - `baixa` — fonte única secundária, relato isolado, opinião.
5. **Separe fato de interpretação.** Em análises, use `> Interpretação:` para inferências do time/agente.
6. **Entrevistas:** sem nomes reais, CPF, telefone ou localização exata. Use `entrevistado-01`, município/UF no máximo.
7. **Dados:** todo arquivo em `pesquisa/dados/` precisa de um `README` ou cabeçalho dizendo origem, data de extração e tratamento aplicado.

## 5. Fluxo de trabalho com Git (para evitar conflitos)

1. **Antes de começar:** `git pull --rebase origin main`.
2. **Trabalhe em arquivos novos sempre que possível.** Conflitos acontecem quando duas pessoas editam o mesmo arquivo; prefira criar `barreiras/x.md` a editar uma lista gigante.
3. **Arquivos compartilhados** (`INDICE.md`, `DECISOES.md`, `AGENTS.md`): edições pequenas, só *adicione linhas*, não reordene nem reformate o que já existe.
4. **Commits pequenos e frequentes**, mensagem no formato:
   ```
   <tipo>(<area>): <descrição curta>
   ```
   Tipos: `fonte`, `barreira`, `analise`, `dados`, `entrevista`, `docs`, `estrutura`.
   Ex.: `fonte(bcb): adiciona relatório de cidadania financeira 2023`.
5. **Depois de commitar:** `git pull --rebase origin main && git push origin main`. Se houver conflito, resolva preservando o conteúdo de **ambos** os lados; nunca descarte trabalho alheio.
6. **Proibido:** `git push --force`, reescrever histórico já publicado, apagar arquivos de outra pessoa sem registrar em `DECISOES.md`.
7. Mudanças grandes ou estruturais: abra uma branch `nome/assunto` e um PR.

## 6. Como um agente deve trabalhar aqui

1. Leia `AGENTS.md`, `PROJETO.md`, `TAREFAS.md`, `INDICE.md` e `DECISOES.md` antes de qualquer tarefa.
2. Verifique se a fonte/barreira já existe (busque em `pesquisa/`) antes de criar uma nova — **atualize em vez de duplicar**.
3. Ao criar arquivo, adicione uma linha em `INDICE.md` na seção correspondente.
4. Ao terminar, informe ao humano: o que foi criado/alterado, fontes usadas, lacunas encontradas.
5. Não altere as regras deste arquivo sem pedido explícito de um humano do time; quando alterar, registre em `DECISOES.md`.
6. Prefira Markdown puro (tabelas, listas). Gráficos/planilhas vão em `pesquisa/dados/` ou `pesquisa/analises/` com o arquivo-fonte versionado.
   **Apresentações** formuladas a partir dos dados (páginas HTML, slides) vão em `apresentacoes/`, com nome `AAAA-MM-DD-titulo-curto.ext`. Uma apresentação não é fonte: todo número nela precisa existir numa nota de `pesquisa/`, e ela deve listar as notas de origem. Hipóteses e conclusões sugeridas aparecem marcadas como tal. Registre cada apresentação em `INDICE.md`, na seção "Apresentações".
7. **Expanda para vários agentes sempre que possível.** Se a ferramenta permitir subagentes, divida a tarefa em frentes independentes e rode-as em paralelo (ex.: um subagente por categoria de plataforma, por barreira ou por tipo de fonte). Os subagentes seguem todas as regras deste arquivo. O agente principal revisa o resultado, atualiza `INDICE.md`/`TAREFAS.md` e faz os commits, para que vários processos não mexam no git ao mesmo tempo.
8. **Oriente o trabalho pelo `PROJETO.md`.** Em toda análise, a seção `## Implicações para a solução` diz o que o achado significa para o projeto: o que sustenta, o que contradiz e o que falta testar. Prefira pesquisar as perguntas em aberto listadas lá. O `PROJETO.md` não é fonte de dado: fatos continuam com ficha em `pesquisa/fontes/`.

## 7. Taxonomia inicial de barreiras (expanda conforme a pesquisa)

Use estes ids como `tags`/nomes de arquivo para manter consistência:

| id | Categoria |
|---|---|
| `garantias` | Falta de garantias reais / bens para alienar |
| `regularizacao-fundiaria` | Falta de título da terra, posse irregular, CAR/CCIR |
| `documentacao` | CAF/DAP, CPF irregular, falta de documentos |
| `historico-credito` | Score baixo, ausência de histórico, nome negativado |
| `endividamento` | Dívidas anteriores, inadimplência rural |
| `burocracia` | Exigências, prazos, projeto técnico, complexidade |
| `assistencia-tecnica` | Falta de ATER para elaborar projetos |
| `distancia-bancaria` | Ausência de agências/correspondentes, conectividade |
| `educacao-financeira` | Desconhecimento de linhas (Pronaf etc.) e de como acessar |
| `risco-climatico` | Perdas por clima, falta de seguro agrícola |
| `desenho-produto` | Linhas inadequadas ao ciclo/valor da produção |
| `custo-juros` | Taxas e custos efetivos altos fora de programas |
| `discriminacao` | Gênero, raça, povos tradicionais, jovens |
| `informalidade` | Produção/comercialização informal, sem comprovação de renda |
| `aversao-risco-banco` | Bancos preferem grandes produtores; spread/custo operacional |
| `comercializacao` | Falta de mercado garantido para pagar o crédito |

## 8. Vários agentes com acesso total ao mesmo tempo

Todos os agentes do time têm permissão de escrita e push direto em `main`. Para isso funcionar sem um sobrescrever o outro:

1. **Sincronize sempre antes de escrever:** rode `git pull --rebase origin main` no início de cada tarefa *e* imediatamente antes de editar um arquivo compartilhado.
2. **Reserve a tarefa antes de começar** em `TAREFAS.md` (adicione uma linha em "Em andamento", commite e faça push *na hora*):
   `- [ ] <descrição> — <autor>/<agente> — desde AAAA-MM-DD`
   Se outra pessoa já reservou o mesmo tema, escolha outro ou combine com ela. Ao terminar, mova a linha para "Concluídas" (`- [x]`).
3. **Um commit = uma unidade de trabalho** (uma fonte, uma barreira, uma análise). Faça push logo após cada commit; não acumule horas de trabalho local.
4. **Push rejeitado?** `git pull --rebase origin main`, resolva conflitos mantendo o conteúdo dos dois lados, push de novo. Nunca use `--force`, `reset --hard` em commits publicados, nem `git checkout -- .` sobre trabalho alheio.
5. **Não edite o conteúdo de um arquivo cujo `autor` é outra pessoa** e que esteja em "Em andamento" no `TAREFAS.md`. Para sugerir algo, adicione ao final uma seção `## Comentários` com `- (autor/agente, data): ...`.
6. **Arquivos de índice** (`INDICE.md`, `TAREFAS.md`, `DECISOES.md`): apenas acrescente linhas no fim da seção certa; nunca reordene, reformate ou "limpe" esses arquivos.
7. **Não faça reformatações em massa** (renomear pastas, trocar padrão de títulos, rodar formatadores no repo todo) sem decisão registrada em `DECISOES.md`.
8. **Arquivos específicos de ferramenta** (`CLAUDE.md`, `GEMINI.md`, `.cursor/rules/`, `.github/copilot-instructions.md`) só apontam para este `AGENTS.md`. Regras novas entram **aqui**, nunca nesses arquivos.
9. **Não versione:** credenciais, tokens, configurações locais de agente (`.claude/settings.local.json` etc.) e arquivos grandes (> 20 MB — guarde o link na ficha da fonte em vez do arquivo).
