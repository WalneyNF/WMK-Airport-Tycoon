![WMK Airport Tycoon — capa oficial](assets/branding/capa-web.webp)

> **Publicação parcial:** este README descreve a distribuição ZIP ATC Studio; arquivos executáveis, áudios e assets ainda não estão todos disponíveis nesta branch. Consulte os commits para verificar a publicação.


# WMK Airport Tycoon — SDU Edition 0.4.3

Simulador educacional de administração aeroportuária, inspirado no gênero Airport CEO, com código e gráficos originais. Abra `index.html` no Chrome ou Edge. Não requer servidor, bibliotecas ou instalação.

## Recursos
- Mapa superior 64 × 44, construção por arraste, zoom e câmera.
- Passageiros individuais com A*, check-in, segurança e embarque.
- Aeronaves em rotas de células, exclusividade de movimento e serviços de solo.
- Economia em W$, combustível, contratação, sandbox e persistência JSON.
- Academia em `manual.html`.

## Testes
`node test.cjs` (Node.js necessário somente para testes).

## Limitações
Protótipo: quatro posições fixas associadas a portões; filas representadas por ocupação e espera, sem separação física completa; aeronaves avançam por células; sem esteiras, veículos dirigíveis ou 3D. Desfazer/refazer apenas em pausa sem operações ativas; histórico reiniciado ao avançar o relógio. Salvamento v0.3 incompatível com versões anteriores. Valores fictícios, não destinados a treinamento operacional real.

## Créditos
Walney Moreira Klein — walneyk@hotmail.com

Licença MIT.

## Laboratório de aeronaves (0.3.1)
- [Manual técnico](manuais/mecanica-aeronaves.html)
- [Laboratório independente](laboratorios/aircraft-lab.html): oito etapas, execução manual ou automática, telemetria e JSON.
- Testes: `node laboratorios/test-aircraft.cjs`. Motor principal permanece inalterado.


## v0.3.2 — Mecânicas independentes

Abra [Laboratórios](laboratorios/index.html) ou [Manuais](manuais/index.html). Oito páginas individuais, com motor compartilhado e ciclo integrado preservado.

## v0.3.3 — Navigation Studio

[Laboratório independente](laboratorios/navegacao.html): construção de pista, taxiways e estacionamento, grafo automático, Dijkstra, curvas e orientação. [Manual](manuais/navegacao.html). Teste: `node laboratorios/test-navegacao.cjs`. Não altera o motor do jogo principal.

## v0.3.4 — Academia
[Portal educacional](academia/index.html), pesquisa oficial, auditoria, metodologia e 16 módulos com exercícios e critérios de aprovação. Motor do jogo preservado. Marca tipográfica provisória; logotipo oficial não estava disponível.

## Pesquisa independente
[Pesquisa comparativa dos quatro simuladores e especificação dos 16 laboratórios](manuais/pesquisa-simuladores.html). Nenhum código ou recurso gráfico de terceiros foi incorporado.

## Pesquisa ampliada e direção 3D

[Pesquisa de aviação e helicópteros](manuais/pesquisa-aviacao-3d.html): 12 capítulos, 23 referências e 24 especificações de laboratório. O jogo definitivo será 3D; a versão atual continua 2D. Nenhuma migração do motor foi executada nesta edição.

## Cenário Santos Dumont 0.4.0
[Manual HTML](manuais/santos-dumont.html) · [Laboratório](laboratorios/navegacao.html). Cenário esquemático, uma pista ativa por vez.

## Caderno de desenvolvimento 3D
[Oito manuais HTML](manuais/studio-3d/index.html). Especificação proposta; jogo 2D preservado.

## v0.4.1
Corrigida a orientação do sprite conforme a rota, incluindo saída e parada. Teste: `node test.cjs`.

## v0.4.2 — Layout e orientação
- Layout de três colunas, menus compactos e centralização do mapa.
- Orientação do avião aplicada ao Canvas, preservada ao parar.
- Testes Node: `node test.cjs`, `node laboratorios/test-aircraft.cjs`, `node laboratorios/test-navegacao.cjs`.
- Versão 2D; curvas contínuas e pushback real ainda não integrados.

## v0.4.3
Percurso obrigatório na pista até a saída conectada mais distante, taxi-in separado e vagas numeradas. Use Novo aeroporto para testar sem rotas salvas antigas. [Manual](manuais/taxi-in-v043.html).

## Identidade visual
Logo e capa oficiais em `assets/branding/`. Aplicadas ao jogo, academia, manuais e laboratórios. Esta revisão visual preserva o motor 0.4.3.

## Academia de cartas aeronáuticas
[Índice](manuais/navegacao-aerea/index.html) · [EFB didático](manuais/navegacao-aerea/efb.html) · [Pesquisa](manuais/navegacao-aerea/simuladores.html).

## Data Studio
Abra `data-studio/index.html` para consultar os cadastros e agendar voos fictícios. Documentação em `manuais/data-studio/index.html`. JSON em `dados/`; `catalogo.js` é um espelho para uso offline.


## Caderno de engenharia
[Pesquisa aprofundada e decisões técnicas](manuais/engenharia/index.html)

## Engenharia aberta
- [Estudo técnico](manuais/open/index.html)
- [Ground Network Lab](laboratorios/ground-network.html)
- Testes: `node core/test.cjs`
- Núcleo experimental independente, ainda não integrado ao jogo principal.

## Living Aviation
- [Roadmap interativo](roadmap.html) com persistência local e importação/exportação JSON.
- [Arquitetura de profissões assumíveis](manuais/living/index.html).
- [Catálogo de 30 profissões planejadas](dados/profissoes.json).

## Fontes e aprendizagem
- [Política e catálogo](manuais/fontes/index.html)
- [Curso de cartas](manuais/fontes/cartas-iniciante.html)
- [Pipeline de evidências](manuais/fontes/pipeline.html)

## Formação virtual
Abra [Academia de carreira](academia/carreira/index.html). Três missões teóricas, certificados, histórico e exportação de perfil. [Manual técnico](academia/carreira/manual.html). Sem validade profissional.

## WMK Studio
Abra `index.html` para os novos cadastros ou `simulador.html` para o jogo original. Consulte `studio/manual.html`.

## WMK AI Studio
Execute `INICIAR-WMK.bat` (Python 3). [Central de provedores](inteligencia/index.html) · [Manual](inteligencia/manual.html). Chat por agente e preenchimento assistido por aba. Os serviços externos podem ter custos; dados reais sugeridos não são automaticamente verificados. O modo original sem IA permanece disponível.

### Configuração de IA pela interface
Abra Provedores de IA, selecione e salve o cadastro, cole a chave e clique em Salvar chave. Busque os modelos automaticamente e salve a lista. Não é necessário PowerShell nem reiniciar o servidor. Credenciais não entram no ZIP ou no JSON exportado.

## Padrão de arquitetura — revisão 1

- 30 personagens do jogo e 12 especialistas IA separados.
- Provedor e modelo ativos globalmente; configuração gráfica.
- [Manual de arquitetura](manuais/padrao-arquitetura.html).
- Grupos e pipelines: catálogos reservados, ainda sem CRUD.
- Testes: `node inteligencia/test-global.cjs`.

## Correção de conexão Groq
Abra exclusivamente pelo INICIAR-WMK.bat para IA. O diagnóstico informa se o backend correto está ativo e diferencia resposta vazia, HTTP 401/403/404/429 e falhas de rede. Não exige PowerShell.

## Groq Fix 2
Cliente HTTP com identificação explícita, Accept JSON e diagnóstico de erros originais com remoção de credenciais. Testes simulados; conexão real não validada.

## Chat Pro

Janela ampliada (96% da largura, 92% da altura), modo tela cheia, seleção de especialistas, busca, histórico individual, Markdown seguro (subconjunto), cópia por mensagem, regeneração, exportação JSON/Markdown e tempo de resposta. Enter envia, Shift+Enter quebra linha. A configuração global e o backend Groq Fix2 permanecem inalterados. Teste: `node inteligencia/test-chat-pro.cjs`. Validação visual local pendente.

## Laboratório de operações e observação
[Operações e live](laboratorios/operacoes/index.html) · [Manual](laboratorios/operacoes/manual.html). Simulação esquemática de chegada/saída, diário local, rádio didático e consulta textual ao instrutor IA global.

## Flight Dynamics Lab v0.1
[Laboratório de voo](laboratorios/voo/index.html) · [Manual](laboratorios/voo/manual.html). 16 etapas isoladas e ciclo completo, modelo cinemático genérico, controles manuais experimentais, vistas 2D e rádio virtual. Teste: `node laboratorios/voo/test.cjs`.

## Academia de rádio
[Abrir manual interativo](academia/radio/index.html): 15 diálogos, MP3 individuais e completos em duas velocidades, glossário, exercícios e diário local. Áudios sintéticos, exemplos fictícios, não destinados à operação real.

## ATC Communication Studio
[Laboratório de conversação](laboratorios/atc/index.html) · [Manual](laboratorios/atc/manual.html). 15 roteiros, três papéis, conversão fonética, voz e instrutor IA global. Validação textual estrita, não operacional.

## V0.11 — publicação parcial
[Núcleo e notas da torre](manuais/torre-v011.md). A distribuição ZIP completa ainda não está nesta branch.


## V0.15 — Consolidação (publicação parcial)
[Registro da consolidação e inventário da distribuição](manuais/consolidacao-v015.md). O pacote local completo ainda não está publicado nesta branch.


## Flight 2027 — laboratório de mapas 3D e FSX (V0.7.5)

[Portal e manuais HTML](laboratorios/flight-2027/index.html) · [Instalação](laboratorios/flight-2027/instalacao.html) · [Arquitetura](laboratorios/flight-2027/arquitetura.html) · [Plano de integração V0.16](laboratorios/flight-2027/integracao-aeroporto.html).

Publicação parcial: documentação e importador versionados. O ZIP executável Flight V0.7.5 foi entregue separadamente e deve ser importado para `laboratorios/flight-2027/app/`. O importador exclui o `.env`. Não altera o motor do aeroporto e não funciona exclusivamente pelo GitHub Pages: exige servidor Python local e, opcionalmente, FSX/SimConnect e credenciais de provedores.
