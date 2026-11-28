# WMK Airport Tycoon — Studio Edition

Plataforma gratuita e aberta de simulação aeroportuária e aprendizagem de aviação, em português.

> **Publicação em andamento:** a branch main contém parte dos núcleos, cadastros e documentação. O pacote Studio local é mais completo; as funcionalidades abaixo descrevem esse pacote, não uma garantia de disponibilidade de todos os arquivos no GitHub. A identidade visual oficial será exibida após a transferência dos assets.

## Visão do projeto

Gestão de aeroportos e companhias, profissões assumíveis pelo jogador, academia de aviação, cartas aeronáuticas, agentes de IA e dados rastreáveis. Prioridade: conhecimento, funcionamento e acessibilidade, não competição gráfica. Licenças virtuais sem validade profissional.

## Estado do pacote Studio

- Cadastros CRUD de aeronaves, aeroportos e agentes com JSON e persistência local.
- Simulador 2D preservado; chegada, taxiamento e estacionamento.
- Academia, avaliações, certificados e documentação técnica.
- Planejados: integração operacional dos agentes, comunicação aeronáutica, ponte aérea, mapas 3D e importação de fontes externas.

## Histórico e documentação do pacote

### Base SDU 0.4.3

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

## Padrão de arquitetura — revisão 1

- 30 personagens do jogo e 12 especialistas IA separados no pacote local.
- Provedor e modelo ativos globalmente; configuração gráfica.
- [Manual de arquitetura](manuais/padrao-arquitetura.html).
- Grupos e pipelines: catálogos reservados, ainda sem CRUD.
- Publicação parcial: núcleo de seleção global e catálogos IA disponíveis; integração completa do Studio e assets ainda pendentes no GitHub.
