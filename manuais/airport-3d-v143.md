# Airport 3D — V14.3

## Distribuição
[Release 14.3](https://github.com/WalneyNF/WMK-Airport-Tycoon/releases/tag/14.3) — arquivo WMK-Airport-3D-v14.3.zip. A publicação do código na branch ainda é parcial.

## Base de desenvolvimento
A versão 14.2 do aeroporto vivo é a referência principal, não o editor 2D Airport Studio. A revisão 14.3 aprimora marcações, estruturas e câmeras e disponibiliza laboratórios de voo pela central. O motor do aeroporto utiliza WebGL próprio; os laboratórios de voo utilizam renderização independente.

## Mapa de módulos
| Componente | Responsabilidade |
|---|---|
| Central | Entrada para simulador, cadastros, academia e laboratórios |
| Mundo vivo | Tráfego, cenário 3D, operações de solo e observação |
| Torre | Controle de tráfego didático |
| Academia | Formação, instrumentos e comunicação |
| Cessna e Boeing | Experimentação de dinâmica de voo e cockpit |
| Cesium | Cenário geográfico do Boeing; integração ao aeroporto principal planejada |

## Plano de integração
1. Georreferenciar o aeroporto e preservar o motor operacional existente.
2. Definir contrato JSON de posição, orientação, identificação e estado de cada aeronave.
3. Vincular vagas, taxiways, pistas e serviços a identificadores estáveis.
4. Transferir controle entre NPC e jogador sem duplicar aeronaves.
5. Sincronizar relógio, meteorologia e eventos.
6. Registrar replay e testar regressões de operações.

## Checklist de validação para cada release
- [ ] Abrir a central e o mundo vivo no Windows.
- [ ] Conferir terminal, pistas, hangares e marcações.
- [ ] Testar câmeras, zoom, tráfego e serviços de solo.
- [ ] Conferir torre, rádio, replay e meteorologia.
- [ ] Abrir Cessna e Boeing e testar os instrumentos.
- [ ] Executar os testes automatizados disponíveis.
- [ ] Verificar integridade do ZIP e links da release.

## Limites
O cenário aeroportuário ainda é procedural. Os simuladores não compartilham estado. A validação visual integral permanece pendente. Não é um simulador certificado nem ferramenta de operação aeronáutica real.

Walney Moreira Klein — walneyk@hotmail.com · MIT.
