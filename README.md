# WMK Aviation Universe — Airport Tycoon V29.7

![Versão](https://img.shields.io/badge/release-29.7-blue) ![Licença](https://img.shields.io/badge/licença-MIT-green) ![Plataforma](https://img.shields.io/badge/plataforma-WebGL%20%7C%20Windows-0078d4)

![WMK](assets/branding/logo.png)

Ecossistema experimental de simulação aeroportuária, planejamento de voo, formação virtual de pilotos e turismo aéreo panorâmico.

## Download e instalação

**[Baixar a distribuição V29.7 em Releases](https://github.com/WalneyNF/WMK-Airport-Tycoon/releases/tag/29.7)** · [Todas as releases](https://github.com/WalneyNF/WMK-Airport-Tycoon/releases)

1. Na release 29.7, baixe o pacote ZIP de distribuição anexado (não o Source code automático).
2. Extraia em uma pasta nova. Preserve separadamente seus arquivos de configuração e bancos pessoais.
3. Instale Python 3, caso necessário, e execute `INICIAR-WMK.bat`.
4. Abra a central em http://127.0.0.1:8769/ ou o [Flight Planner](http://127.0.0.1:8769/laboratorios/voo/planner.html).
5. Use Chrome ou Edge com WebGL habilitado. Cesium e mapas online precisam de internet.

## Novidades da V29.7 — Scenic World

| Sistema | Recursos |
|---|---|
| Flight Planner | Rotas personalizadas, waypoints, biblioteca JSON, estimativas de distância e consumo |
| Panorama Livre | Percurso automático, 19 perspectivas de câmera, movimento da cabeça pelo mouse, campo de visão ajustável |
| Mini GPS | Zoom independente, acompanhamento, escala, nomes, rota planejada e trajetória realizada |
| Passeio | Velocidades de 0,1× a 20×, pausa e retomada |
| Fotografia virtual | Captura da cena, nome, descrição, coordenadas da aeronave e associação à rota |
| Galeria | Miniaturas recolhíveis, modal ampliado, edição, exportação e importação de álbuns |
| V29.7 | Comandos destacados de pausa, fotografia e galeria, inclusive na visão maximizada |

### Primeiro passeio

- Clique em **R22 · passeio rápido** ou construa seu próprio percurso.
- Selecione **Panorama Livre** e arraste o mouse para observar a paisagem.
- Use **+ Vista / − Vista** para zoom panorâmico, independente do GPS.
- Escolha 0,1× para contemplação lenta ou 1× para tempo normal.
- Clique em **PAUSAR** ou **TIRAR FOTO**; a captura pausa automaticamente o percurso.
- Preencha nome e descrição e salve. Use **GALERIA** ou **MINIATURAS** para consultar as fotos e **RETOMAR** para continuar.
- Ao repetir a rota, memórias próximas podem aparecer no painel lateral.

As fotografias são armazenadas no IndexedDB do navegador. Exporte os álbuns regularmente para backup. As coordenadas representam a aeronave na captura, não necessariamente o objeto fotografado.

## Outros módulos da distribuição

Airport Studio 3D, Aeroporto Vivo, operações de solo, torre ATC, Aviation Studio, Data Studio, academia de carreira com provas e certificados virtuais, laboratórios C172/B737/R22 e Central IA.

Na instalação local, consulte `roadmap.html` e `manuais/v28/index.html`, incluindo os manuais de passeio, minimapa, fotografia e memórias.

## Limitações e próximos passos

A navegação panorâmica é automática e didática, não uma simulação física completa. A cabine é uma representação 2D; terreno volumétrico, modelos completos de aeronaves, pesquisa geográfica mundial e integração operacional FSX/X-Plane permanecem em evolução. A captura WebGL e os mapas dependem dos provedores e do navegador. A branch principal pode conter apenas parte do projeto; utilize a distribuição da release para execução.

**Autor:** Walney Moreira Klein — walneyk@hotmail.com. Código próprio sob licença [MIT](LICENSE). Serviços e dados externos seguem suas próprias condições. Certificados e procedimentos são exclusivamente recreativos e educacionais, sem validade aeronáutica profissional.

---

<details>
<summary>Histórico preservado — V14.3 e versões anteriores</summary>

# WMK Airport Tycoon — Airport 3D V14.3

![Versão](https://img.shields.io/badge/release-14.3-blue) ![Licença](https://img.shields.io/badge/licença-MIT-green) ![Plataforma](https://img.shields.io/badge/plataforma-WebGL%20%7C%20Windows-0078d4)

Simulador educacional de operações aeroportuárias, administração, controle de tráfego aéreo e pilotagem, inspirado no Aeroporto Santos Dumont (SBRJ). O objetivo é unir um aeroporto vivo em 3D à academia de aviação e à gestão empresarial em W$.

## Download e instalação

**[Baixar WMK Airport 3D V14.3 (ZIP)](https://github.com/WalneyNF/WMK-Airport-Tycoon/releases/download/14.3/WMK-Airport-3D-v14.3.zip)** · [Página da release 14.3](https://github.com/WalneyNF/WMK-Airport-Tycoon/releases/tag/14.3)

1. Baixe o arquivo acima em Releases (não o ZIP automático de código-fonte).
2. Extraia em uma pasta nova no Windows.
3. Tenha Python 3 instalado e execute `INICIAR-WMK.bat`.
4. Na central, abra **Aeroporto Vivo — Simulador 3D**.
5. Utilize Chrome ou Edge com WebGL habilitado. Os mapas online e serviços de IA opcionais precisam de internet; determinados serviços requerem credenciais próprias.

## Módulos e recursos da distribuição 14.3

| Módulo | Recursos |
|---|---|
| Aeroporto Vivo 3D | Renderizador WebGL próprio, pátio, pistas, terminais, hangares e tráfego simulado |
| Torre de controle | Instrumentos, observação e operações ATC didáticas |
| Operações de solo | Veículos de serviço, profissionais e bots |
| Ambiente | Meteorologia, iluminação e câmeras |
| Academia | Formação virtual, rádio e materiais educacionais |
| Cessna 172 | Laboratório independente de voo |
| Boeing 737-800 | Laboratório independente com instrumentos digitais e cenário Cesium |
| Gestão | Cadastros, frota, tripulação e economia simulada |
| Inteligência artificial | Ferramentas e instrutores opcionais |
| Replay | Observação e revisão das operações |

### Novidades da V14.3

- Continuação da base original do Aeroporto 3D V14.2, sem substituição pelo editor 2D.
- Revisão visual de pistas, pátios, terminais e hangares.
- Melhorias de rotação e zoom das câmeras.
- Acesso aos laboratórios Cessna e Boeing pela central.

O cenário do aeroporto principal permanece procedural; Cesium está disponível no laboratório Boeing. Os módulos de voo ainda não compartilham o estado operacional do aeroporto. A validação visual desta revisão está pendente.

## Direção do projeto

O aeroporto 3D é a base principal. Os simuladores de voo são módulos complementares que futuramente compartilharão aeronaves, posições, horários e operações com o aeroporto. O editor Airport Studio publicado na branch é experimental e não substitui o mundo vivo.

| Etapa proposta | Objetivo |
|---|---|
| 14.4 | Terreno geográfico Cesium no aeroporto principal |
| 14.5 | Terminal e hangares mais detalhados |
| 14.6 | Aeronaves 3D e animações |
| 14.7 | Veículos de serviço controláveis |
| 14.8 | Integração do Cessna |
| 14.9 | Integração do Boeing |
| 15.0 | Estado compartilhado entre aeroporto, torre e voo |

Veja o [registro de evolução 14.3](manuais/airport-3d-v143.md) e o [roadmap histórico](roadmap.html).

## Distribuição e código-fonte

A release contém o pacote de execução. A branch principal ainda contém apenas uma publicação parcial do código e da documentação histórica. Alguns links do histórico abaixo apontam para arquivos presentes somente nas distribuições ZIP. Não utilize a branch como se fosse a instalação completa.

**Autor:** Walney Moreira Klein — walneyk@hotmail.com. Código próprio sob licença [MIT](LICENSE). Serviços externos e respectivos dados seguem suas próprias condições. Projeto educacional experimental, não certificado para instrução ou operação aeronáutica real.

---

<details>
<summary>Histórico de desenvolvimento anterior à V14.3</summary>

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


</details>

</details>
