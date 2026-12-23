# Estudo de viabilidade e análise custo-benefício: Rua Ricardo Jorge

Gerado por `mobilidados run` a partir das tabelas em `tables/` e da configuração do caso (`[appraisal]`). Cada valor diz de onde vem e com que grau: **M** medido · **D** documento oficial · **I** inferido · **P** pressuposto · **NE** não encontrado. Método em docs/appraisal.md.

## Resumo

- Nos troços com estacionamento dos dois lados (117,5 m), a largura livre mediana é de 4,90 m; dois autocarros lado a lado precisam de pelo menos 5,00 m só com a carroçaria (5,80 m com espelhos).
- Nos dias úteis, às 17h–19h, a diferença entre o tempo dos autocarros no troço entre paragens e o que os troços vizinhos explicariam foi de +49% (intervalo de 90%: +34% a +65%), cerca de 14 s por passagem (6 a 24 s), segundo posições GPS arquivadas por terceiros (por ano: 2025: +60%; 2026: +4%, não informa: o arquivo guardou muito menos registos nesse ano).
- No núcleo (o atraso medido na ponta, com valores unitários: 4 inferidos e 11 pressupostos), nenhuma opção compensa os lugares que retira: a de menor perda é a A (VAL de −11 100 €, benefício/custo 0,57, probabilidade de VAL > 0 de 6%).
- O núcleo conta por inteiro o preço de estacionar noutro sítio, como se os parques perto estivessem cheios: a sua ocupação não é conhecida. Se tiverem lugares vagos, esse preço é uma transferência e o VAL da opção A no núcleo passa a 5 100 €.
- O núcleo admite também que nenhum carro deslocado encontra lugar livre perto e que todos pagam um lugar noutro sítio: a ocupação noturna das ruas vizinhas não é conhecida. Se todos encontrarem lugar perto e perderem só o tempo de o procurar e de andar (130 € por ano, pressuposto), o VAL no núcleo passa a positivo em A (8 000 €), D (5 600 €) e G (190 €).
- Para a opção A compensar no núcleo, seria preciso, por exemplo, um excesso de 25,4 s por passagem (medido: 14,5 s, até 23,9 s); ou que um lugar valesse no máximo 310 € por ano a quem o perde (central: 560 €).
- Juntando os mecanismos que a medição ainda não vê, com valores não medidos (4 documentados, 8 inferidos e 11 pressupostos), a opção de maior VAL esperado, a D, compensa: VAL esperado de 43 200 € (37 200 € a valores centrais), benefício/custo 1,76, positivo em 79% das simulações (benefício/custo de cada opção: B 1,33; C 1,37; A 2,24; D 1,76; E 1,56; G 1,31; H 1,05). O resultado assenta sobretudo em quem embarca depois da rua e ainda apanha o atraso, face à estimativa pela conservação do fluxo (+25 200 €, inferido); parte do preço do parque que é uma transferência: o parque tem lugares vagos (+22 000 €, pressuposto) e parte dos carros deslocados que encontra lugar a menos de 150 m (+14 400 €, pressuposto), nenhum medido; e as simulações sorteiam intervalos que, para os valores pressupostos, são juízos, não frequências observadas.
- O excesso fora da ponta (1,8 s por passagem) não foi medido: deriva do da ponta pela frequência com que os autocarros se encontram fora da ponta no cruzamento (R. Cor. Marques Leitão, 76,2–95,2 m), que não se distingue do acaso (p = 0,251, reamostrando dias inteiros); a medição não exclui que seja 0.
- O que mais pode mudar a decisão, e por isso mais vale medir: excesso de tempo por passagem na ponta (s, intervalo de 90%); excesso por passagem fora da ponta (todos os dias); parte do preço do parque que é uma transferência: o parque tem lugares vagos.
- Fora das contas, a opção D melhora: fiabilidade da viagem de autocarro (o stress de não saber quando se chega); acesso ao comboio e ao metro; ruído e ar na rua; acesso de veículos de socorro; referência municipal de desenho de rua; reversibilidade; e piora: qualidade de vida de quem estaciona na rua.
- A alternativa R (um espaço de cruzamento: o estacionamento de um lado retirado em cerca de 20 m a meio do troço B2, onde um autocarro se desvia para o outro passar) retira cerca de 4 lugares e precisaria de poupar 7,5 s por passagem na ponta, mais do que os cerca de 4 s que o atraso medido guarda nos seus troços: o atraso medido não a paga.
- Os dados que fecham estas contas: os registos de passagem pedidos à Carris (o atraso de hoje, a qualquer hora, e a sua dispersão), uma contagem noturna dos lugares livres a menos de 150 m, e uma contagem do tráfego na rua.

## O problema

Nos troços com estacionamento dos dois lados (117,5 m), a largura livre mediana é de 4,90 m; dois autocarros lado a lado precisam de pelo menos 5,00 m só com a carroçaria (5,80 m com espelhos). Sem o estacionamento de um lado, a mediana passaria a 6,91 m. Nos dias úteis, às 17h–19h, a diferença entre o tempo dos autocarros no troço entre paragens e o que os troços vizinhos explicariam foi de +49% (intervalo de 90%: +34% a +65%), cerca de 14 s por passagem (6 a 24 s), segundo posições GPS arquivadas por terceiros (por ano: 2025: +60%; 2026: +4%, não informa: o arquivo guardou muito menos registos nesse ano).

Esse excesso não está só nos troços estreitos: 6,2 s estão dentro deles e 8,4 s nos cruzamentos entre eles. No cruzamento (R. Cor. Marques Leitão, 76,2–95,2 m), os autocarros têm um autocarro em sentido contrário na rua em 26% das vezes, contra 16% por acaso (p = 0,001, reamostrando dias inteiros): é ali que os autocarros perdem tempo quando outro vem em sentido contrário. As posições, guardadas de minutos a minutos, não mostram o que fazem (esperar, ficar frente a frente, recuar); mas um autocarro de 12 m não cabe de lado num cruzamento destes para deixar passar outro. Por isso se conta como removível, no valor central, o excesso dos troços estreitos e desse cruzamento (73% do total). Nesse cruzamento, os autocarros que seguem para o troço B1 perdem 7,9 s (intervalo de 90%: 4,0–11,9 s) e os que seguem para o B2, −0,1 s (−4,5–4,4 s): alargar um troço só tira o atraso dos que entram nele.

## As opções

Cada opção retira o estacionamento de um dos lados nos troços indicados, sempre ou só a certas horas. A situação de referência é não fazer nada.

| opção | descrição | metros | lugares | quando |
| --- | --- | ---: | ---: | --- |
| B | um lado, sempre, nos três troços com estacionamento dos dois lados | 117,5 | 21 | sempre |
| C | um lado, sempre, só no troço B2, o mais longo | 54,0 | 10 | sempre |
| A | um lado, sempre, só no troço B1, à entrada sudoeste | 35,5 | 6 | sempre |
| D | um lado, sempre, nos troços B1 e B2 | 89,5 | 16 | sempre |
| E | um lado, das 7h às 20h nos dias úteis, nos três troços | 117,5 | 21 | dias úteis, 7h–20h |
| G | um lado, das 16h às 20h nos dias úteis, nos três troços | 117,5 | 21 | dias úteis, 16h–20h |
| H | um lado, das 16h às 20h nos dias úteis, só no troço B2 | 54,0 | 10 | dias úteis, 16h–20h |

Opções consideradas e não avaliadas:

- Sentido único para o trânsito geral, mantendo os autocarros nos dois sentidos: exige uma via BUS em contrassentido que não cabe em 4,90 m com estacionamento dos dois lados, e mudaria o trânsito das ruas vizinhas; fica fora deste estudo, que não tem modelo de tráfego.
- Desviar uma das carreiras: medido na rede de ruas em appraisal_detours.csv e appraisal_reroutes.csv. Acaba com os encontros entre autocarros, mas não com os encontros com ligeiros e furgões, e tira paragens a quem as usa. A 744 faria um percurso mais longo. A 46B entra na rua para servir duas paragens: sem ela faria um caminho mais curto, e o valor do seu desvio vem sobretudo desse atalho, não dos encontros que acaba; a rede de ruas usada não conhece os sentidos proibidos nem as viragens que um autocarro pode fazer, por isso o atalho tem de ser verificado no local. Os valores das tabelas vêm antes do custo para quem perde as paragens. A decisão é de rede, da Carris, com as entradas e saídas por paragem.
- Mais fiscalização do estacionamento: os carros estão em lugares marcados, por isso fiscalizar não alarga a faixa livre.

## Viabilidade

| dimensão | verificação | resultado | grau | fonte |
| --- | --- | --- | --- | --- |
| técnica | Largura livre sem o estacionamento de um lado (mediana) face a dois autocarros, só carroçaria | 6,91 m / 5,00 m: cumpre | I | without_parking.csv, width_budget.csv |
| técnica | Largura livre sem o estacionamento de um lado (mediana) face a dois autocarros, com espelhos | 6,91 m / 5,80 m: cumpre | I | without_parking.csv, width_budget.csv |
| técnica | Largura livre sem o estacionamento de um lado (mediana) face a Lisboa: o Desenho da Rua – Manual de espaço público, p. 152 | 6,91 m / 6,80 m: cumpre | D | standards_comparison.csv |
| técnica | Largura livre sem o estacionamento de um lado (mediana) face a Buses in Urban Developments, p. 25 | 6,91 m / 6,20 m: cumpre | D | standards_comparison.csv |
| técnica | Largura livre sem o estacionamento de um lado (mediana) face a Portaria n.º 135/2020, de 2 de junho: alteração ao Regulamento Técnico de Segurança contra Incêndio em Edifícios (RT-SCIE, Portaria n.º 1532/2008), republicado em anexo, p. 69 | 6,91 m / 6,00 m: cumpre | D | standards_comparison.csv |
| técnica | Largura livre sem o estacionamento de um lado (mediana) face a Schriftliche Anfrage Drucksache 19/25490, Antwort vom 27.03.2026, p. 3 | 6,91 m / 6,50 m: cumpre | D | standards_comparison.csv |
| social | Lugares retirados face ao estacionamento cartografado a menos de 150 m | 2,5% a 3,0% | I | cartografia municipal: cerca de 779 lugares cartografados (área ÷ profundidade da faixa ÷ comprimento de um lugar); a ocupação não é conhecida |
| social | Lugares retirados face ao estacionamento cartografado a menos de 300 m | 0,9% a 1,1% | I | cartografia municipal: cerca de 2207 lugares cartografados (área ÷ profundidade da faixa ÷ comprimento de um lugar); a ocupação não é conhecida |
| legal | Numa faixa de rodagem estreitada por obras ou obstáculos ocasionais, salvo se houver circulação alternada, a largura deixada à circulação não pode ser inferior a 5,8 m onde circulem automóveis pesados. A regra é para obras e obstáculos, não para estacionamento; mas mostra a largura que o próprio Regulamento considera necessária para pesados nos dois sentidos, e a largura livre medida, 4,90 m, fica abaixo dela. |  | D | Regulamento de Sinalização do Trânsito (Decreto Regulamentar n.º 22-A/98), art. 87.º, n.º 4 |
| legal | Compete à Câmara Municipal deliberar sobre o estacionamento de veículos nas vias públicas. |  | D | Lei n.º 75/2013, anexo I, art. 33.º, n.º 1, alínea rr) |
| legal | Uma proibição de estacionar sinaliza-se com o sinal C15; uma proibição por horas e dias, com um painel adicional do modelo n.º 7d (dias da semana e horas do dia). |  | D | Regulamento de Sinalização do Trânsito (Decreto Regulamentar n.º 22-A/98), sinais de proibição e painéis adicionais |
| operacional | A Carris registou 1 284 interrupções por estacionamento indevido em 2025 (1 365 em 2024), com 824 horas de impacto, em 229 arruamentos; a velocidade média de exploração desceu, e a Carris diz trabalhar com a Câmara em medidas na rede viária para cumprir horários. |  | D | Carris, Relatório e Contas 2025, p. 29–30; Relatório e Contas 2024, p. 26–27 |
| social | O plano da EMEL para 2026-2029 prevê 11 parques novos (3 115 lugares), nenhum em Alvalade; a Junta de Freguesia pede um parque subterrâneo junto à Av. da Igreja para os moradores. |  | D | EMEL, Plano de Atividades e Orçamento 2026-2029, quadro 3-1; Junta de Freguesia de Alvalade, Plano de Atividades 2022 |
| legal | O Código da Estrada obriga quem conduz a manter «distância lateral suficiente para evitar acidentes» dos veículos que transitam na mesma faixa, no mesmo sentido ou em sentido oposto (coima de 60 € a 300 €), e fixa 1,5 m para ultrapassar uma bicicleta. Com 4,90 m livres, um autocarro e um ligeiro que se cruzam ficam com 0,60 m entre eles e os carros estacionados, dos dois lados somados. |  | D | Código da Estrada, art. 18.º, n.os 2 a 4; width_budget.csv, passing_practice.csv |
| legal | O regulamento de segurança contra incêndio em edifícios pede 6 m de largura útil nas vias de acesso a edifícios com mais de 9 m de altura e admite outras características, fundamentadas, em zonas edificadas cuja rede viária não possa ser corrigida. Aplica-se no licenciamento dos edifícios; para esta rua é uma referência, não uma regra que ela viole. Hoje há 4,90 m livres; com um lado livre, 6,91 m. |  | D | Portaria n.º 1532/2008, republicada pela Portaria n.º 135/2020, art. 4.º, n.º 7, e art. 5.º, n.º 1, al. a) |
| operacional | A cartografia municipal mostra um quartel de bombeiros a cerca de 36 m da rua (a paragem no extremo sudoeste chama-se Bombeiros Alvalade). Um veículo de bombeiros (até 2,55 m) e um autocarro precisam de 6,25 m para se cruzarem com a margem dos guias de desenho; hoje há 4,90 m. Se os veículos de socorro usam a rua, o Regimento de Sapadores Bombeiros o dirá. |  | D | Cartografia municipal 1:1000, camada QuartelDeBombeiros; passing_practice.csv |
| social | Há escolas perto: uma escola básica e secundária a cerca de 90 m, uma creche a cerca de 100 m e escolas primárias a partir de cerca de 130 m. As saídas das escolas podem explicar parte do atraso concentrado entre as 17h e as 18h; e, numa rua mais larga junto a escolas, a velocidade dos automóveis tem de ser medida antes e durante o ensaio. |  | D | Cartografia municipal 1:1000, camadas EscolaPrimaria, EscolaPreparatoriaEOuSecundaria, Creche e JardimDeInfancia; delay_by_hour.csv |

## Análise custo-benefício

Análise económica incremental de cada opção face a não fazer nada, segundo o *Economic Appraisal Vademecum 2021-2027* da Comissão Europeia: preços constantes de 2025, 10 anos, taxa social de desconto de 5% (e 3% / 7% como teste). Os benefícios e o custo do estacionamento escalam com o cumprimento: um carro que fica bloqueia o autocarro e guarda o lugar. Taxas e tarifas são transferências e ficam de fora. O preço de estacionar noutro sítio conta-se como o valor de um lugar para quem o perde; é uma transferência só onde o parque tem lugares vagos, o que a camada alargada considera e o núcleo não.

As contas fazem-se em duas camadas. O **núcleo** conta o tempo que os autocarros perdem na ponta da tarde, o valor dos lugares retirados para quem os perde, a obra e a fiscalização. O atraso é medido; os valores unitários que o convertem em dinheiro não: uns vêm de documentos, outros são inferidos ou pressupostos, e a tabela abaixo dá o grau de cada um. O núcleo conta por inteiro o preço de estacionar noutro sítio, como se os parques perto estivessem cheios (a ocupação deles não é conhecida). A **camada alargada** junta-lhe o que a medição ainda não vê, cada mecanismo com um valor central e um intervalo, de fonte publicada quando a há e pressuposto (grau P) quando não: o tempo perdido fora da ponta e ao fim de semana; a fiabilidade (um atraso imprevisto pesa mais do que um atraso habitual, e a quem muda para o comboio ou o metro pode custar a ligação); os carros retidos atrás dos autocarros; os novos passageiros que um autocarro mais rápido e mais certo atrai, e os custos externos das viagens que deixam o carro (congestionamento, acidentes, ruído, poluição, clima); os danos por toques. Do lado dos custos: quem encontra lugar perto perde só uma caminhada, e pode ser precisa acalmia de tráfego. O stress de conduzir que os novos passageiros deixam já está no ganho que os leva a mudar (a regra da metade): não se conta duas vezes. O resto (qualidade de vida, ruído e ar na rua, segurança, acesso de emergência) fica nos critérios sem preço, mais abaixo.

### Valores usados

| valor | camada | mínimo | central | máximo | unidade | grau | fonte |
| --- | --- | ---: | ---: | ---: | --- | --- | --- |
| Valor do tempo de um passageiro | núcleo | 3,88 | 6,00 | 7,76 | €/h | I | Eurostat lc_lci_lev, Portugal 2025: 19,40 €/h de custo da mão de obra; EAV 2021-2027, p. 55: deslocações pendulares a 25–40 % e outras a 20–35 % desse valor; na ponta da tarde admite-se uma maioria de regressos a casa (P) |
| Peso do tempo de atraso face ao tempo a bordo | núcleo | 1,00 | 1,50 | 2,50 |  | P | EAV 2021-2027, quadro 7: tempo em congestionamento 1,5; atraso no transporte público 2,5–4, este para atrasos imprevistos; o atraso medido repete-se todos os dias úteis, por isso o valor central é o do congestionamento |
| Passageiros a bordo, na ponta da tarde | núcleo | 13,10 | 20,00 | 30,00 | passageiros | P | Carris, Relatório e Contas 2024, p. 14 e 26–27: taxa de ocupação dos autocarros 19,58 % × 2 270 milhões de lugares·km ÷ 33,969 milhões de veículos·km = 13,1 passageiros em média no dia; a Carris não publica a ocupação por carreira nem por hora, e na ponta admite-se mais |
| Custo de uma hora de autocarro parado | núcleo | 0,00 | 34,60 | 55,50 | €/h | I | Carris, Relatório e Contas 2024: gastos com o pessoal 94,07 M€ ÷ 2,718 milhões de veículos·hora = 34,6 €/h; todos os gastos operacionais (150,93 M€) dariam 55,5 €/h; 0 se o atraso não alterar horários nem turnos |
| Ocupação dos lugares retirados | núcleo | 0,85 | 0,95 | 1,00 |  | P | A ocupação das ruas vizinhas não foi encontrada (NE); a Junta de Freguesia (Plano de Atividades 2022) pede um parque subterrâneo junto à Av. da Igreja para as necessidades dos moradores, e a EMEL (Plano 2026-2029) aponta a pressão dos dísticos de residente |
| Preço anual de estacionar noutro sítio, para quem perde o lugar | núcleo | 264,00 | 555,60 | 2 100,00 | €/ano | I | Mínimo: avença noturna da EMEL e da Telpark, 22 €/mês (Observador, 20/03/2025). Central: avença R24 da EMEL para residentes, 46,30 €/mês (DN, citando a EMEL). Máximo: lugar de garagem arrendado em Alvalade, cerca de 175 €/mês (anúncios Imovirtual, 150–200 €/mês). O tempo a pé até ao parque conta à parte (carpark_walk) |
| Opção E: parte do valor do lugar perdida das 7h às 20h nos dias úteis | núcleo | 0,40 | 0,55 | 0,75 |  | I | Avenças da EMEL e Telpark: noturna (18h–10h e fins de semana) 22 €/mês contra 46,30 €/mês por 24 h, donde (46,30 − 22) ÷ 46,30 = 0,52 do valor está no dia útil |
| Opções G e H: parte do valor do lugar perdida das 16h às 20h nos dias úteis | núcleo | 0,25 | 0,45 | 0,70 |  | P | Quem deixa o carro durante o dia tem de o tirar antes das 16h, e quem chega entre as 16h e as 20h não pode estacionar desse lado: são as horas de chegada a casa; sem dados de uso dos lugares, é um pressuposto, e o valor de inversão diz quanto pode valer |
| Cumprimento de uma proibição permanente | núcleo | 0,80 | 0,90 | 1,00 |  | P | Pressuposto; a Carris registou 1 365 interrupções por estacionamento indevido em 2024 (Relatório e Contas 2024, p. 26) |
| Cumprimento de uma proibição por horas | núcleo | 0,60 | 0,80 | 0,95 |  | P | Pressuposto; uma proibição por horas pede fiscalização às horas certas |
| Sinal vertical colocado (C15, com painel adicional se houver horário) | núcleo | 150,00 | 300,00 | 600,00 | € | P | Pressuposto: não se encontrou um preço unitário público em Portugal; a obra pesa pouco no resultado (appraisal_tornado.csv) |
| Marcação no pavimento, por metro | núcleo | 2,00 | 5,00 | 15,00 | €/m | P | Pressuposto, como o anterior; metade é repintada a cada 5 anos |
| Fiscalização a mais de uma proibição por horas | núcleo | 0,00 | 1 000,00 | 5 000,00 | €/ano | P | Pressuposto; 0 se couber nas rondas da EMEL e da Polícia Municipal |
| Crescimento real do rendimento por pessoa | núcleo | 0,00 | 0,01 | 0,02 | por ano | P | EAV 2021-2027, p. 59: os valores unitários crescem com o PIB por pessoa (elasticidade 1 para o valor do tempo calculado do custo da mão de obra do Eurostat, 0,8 para as externalidades); aqui também o custo da Carris e o valor de um lugar, para que os dois lados cresçam por igual. Banco de Portugal (junho de 2026): PIB real +1,8 % em 2026, +1,6 % em 2027, +1,8 % em 2028; o crescimento da população não foi verificado (NE), por isso se admite 1 % por pessoa, entre 0 e o crescimento do PIB |
| Comprimento de um lugar | núcleo | 5,00 | 5,50 | 6,00 | m | P | Como no registo de factos (profiles.parking_space_m) |
| Excesso por passagem fora da ponta (todos os dias) | alargada | 0,00 | 1,80 | 8,00 | s | I | Inferido, não medido: o método compara a ponta com o resto do dia, que é a sua base, e não pode medir o resto do dia. O valor central (que substitui o 3,0 configurado) é o excesso medido na ponta multiplicado pela razão entre o excesso de encontros fora da ponta e na ponta, no cruzamento onde os autocarros comprovadamente se encontram (delay_copresence.csv): admite o mesmo tempo perdido por encontro. Mínimo 0: fora da ponta, o tempo no troço é igual ao dos troços de controlo à mesma escala (delay_by_hour.csv), e o excesso de encontros fora da ponta, contra o acaso lido hora a hora, não é significativo (p ≈ 0,25). Os registos de passagem pedidos à Carris medem-no |
| Passageiros a bordo, fora da ponta | alargada | 8,00 | 12,00 | 13,80 | passageiros | I | Carris, Relatório e Contas 2025, p. 16: 488,5 milhões de passageiros·km ÷ 35,4 milhões de veículos·km = 13,8 passageiros em média, todo o dia e toda a rede; fora da ponta, menos (P) |
| Parte do atraso que o passageiro não pode prever (um autocarro retido por outro) | alargada | 0,00 | 0,30 | 0,70 |  | P | Sem dados da distribuição dos tempos de passagem; a cauda dessa distribuição (passagens de minutos em vez de segundos) nos registos pedidos à Carris mede-a |
| Peso do atraso imprevisto face ao tempo a bordo | alargada | 2,50 | 3,00 | 4,00 |  | D | EAV 2021-2027, quadro 7: atraso no transporte público, 2,5 a 4 vezes o tempo a bordo |
| Parte dos passageiros que muda para o comboio ou o metro mais adiante | alargada | 0,10 | 0,25 | 0,40 |  | P | Horário GTFS da Carris: a 744 liga a rua à Estação de Entrecampos (cerca de 12 min; CP, Fertagus, metro) e à Gare do Oriente (cerca de 14 min); a 46B ao Campo Grande e a Entrecampos (metro). Um atraso faz perder o comboio marcado: para quem muda, o atraso pesa como atraso imprevisto. A parte dos que mudam não é publicada |
| Parte do atraso nos cruzamentos sem autocarros em sentido contrário que se deve a ligeiros, furgões e pesados | alargada | 0,00 | 0,50 | 1,00 |  | P | O Código da Estrada exige «distância lateral suficiente» entre veículos que se cruzam (art. 18.º, n.º 2). Com as margens dos guias de desenho de ruas (CIHT 2018, B.2.2: 6,2 m para dois autocarros), um autocarro também não se cruza com um ligeiro, um furgão ou um pesado em 4,90 m (passing_practice.csv); no cruzamento da R. Constantino Fernandes, os autocarros para sudoeste perdem 8,1 s (90%: 4,0 a 12,7) à entrada de B2, sem mais autocarros em sentido contrário do que o acaso dá na mesma hora (delay_copresence.csv). Os autocarros não são mais frequentes entre as 17h e as 18h do que noutras horas (trips_per_hour.csv), mas é aí que o atraso se concentra (delay_by_hour.csv): o resto do trânsito dessa hora explica-o melhor do que os encontros entre autocarros. Admite-se que metade se deve a veículos em sentido contrário no troço seguinte, que a supressão também resolve; a outra metade, ao trânsito do próprio cruzamento. Uma contagem classificada com vídeo fixa-o |
| Quilómetros a mais por dia, à procura de lugar, de quem encontra lugar perto | alargada | 0,00 | 0,50 | 1,30 | km por dia | P | Pressuposto: dos 4 minutos por dia de procura e caminhada de quem encontra lugar a menos de 150 m (walk_cost), cerca de 2 a circular a 15 km/h (0,5 km); máximo: os 4 minutos a circular a 20 km/h (1,3 km). Valorizados aos custos externos por passageiro·km (external_cost_pkm) × pessoas por carro: congestionamento, poluição, clima, ruído e acidentes |
| Quem embarca depois da rua e ainda apanha o atraso, face à estimativa pela conservação do fluxo | alargada | 0,50 | 1,00 | 1,50 | × | I | Quem embarca nos km que o autocarro ainda percorre depois da rua (horário GTFS, downstream_km.csv) = passageiros a bordo × esses km ÷ a viagem média (3,7 km, Carris 2025). O intervalo, de metade a uma vez e meia, cobre também o atraso que o autocarro recupera nos km seguintes (mínimo) ou que cresce com os autocarros em grupo (máximo); as entradas por paragem e os registos de passagem pedidos à Carris fixam-no |
| Parte de quem embarca depois da rua que acerta a chegada à paragem pelo horário | alargada | 0,55 | 0,74 | 0,92 | parte | I | Ingvardson, Nielsen, Raveau e Nielsen (2018), Transportation Research Part C 90, 292–306, dados de bilhética de Copenhaga: os passageiros dividem-se entre os que chegam ao acaso e os que acertam a chegada pelo horário, mais estes quanto maior o intervalo; 55% a 10 min, 74% a 20 min, 90% a 30 min, 92% a 60 min, citados por outro estudo (o texto integral não pôde ser lido daqui). A 744 passa a cada cerca de 17 min, a 46B a cada cerca de 40. A TfL avalia as carreiras com até 4 autocarros por hora pela pontualidade, e as mais frequentes pelo tempo de espera em excesso |
| Peso do tempo de espera face ao tempo a bordo | alargada | 1,50 | 1,75 | 2,00 | × | D | EAV, quadro 7: tempo de espera e a pé, 1,5 a 2 vezes o tempo a bordo |
| Carros retidos atrás de um autocarro parado ou preso | alargada | 0,00 | 0,50 | 2,00 |  | P | Sem contagem de tráfego na rua (NE); uma contagem num dia útil fixa-o |
| Pessoas por carro | alargada | 1,20 | 1,40 | 1,70 | pessoas | I | Handbook on the external costs of transport (2019), quadro 94: 1,7 pessoas por carro na UE28; nas deslocações urbanas e pendulares é menos (P) |
| Elasticidade da procura do autocarro ao tempo a bordo (valor absoluto) | alargada | 0,40 | 0,60 | 0,65 |  | D | RAND Europe e SYSTRA para o DfT (2018), secção 6.6: −0,60 a longo prazo (Wardman 2012: −0,55 lazer, −0,65 pendular); Paulley et al. (2006): cerca de −0,4 |
| Tempo a bordo de uma viagem de autocarro, em média | alargada | 10,00 | 16,00 | 25,00 | min | I | Carris, Relatório e Contas 2025, p. 16: 488,5 milhões de passageiros·km ÷ 131,8 milhões de passageiros = 3,7 km por viagem; a cerca de 14 km/h (P), cerca de 16 min |
| Parte dos novos passageiros que deixa o carro | alargada | 0,24 | 0,25 | 0,30 |  | D | RAND Europe e SYSTRA para o DfT (2018), quadro 26: numa melhoria do autocarro, 0,25 dos novos passageiros vinham do carro (áreas metropolitanas), 0,30 onde não há metro ligeiro, 0,24 na média nacional |
| Comprimento da viagem de carro substituída | alargada | 2,50 | 3,70 | 5,00 | km | I | Igual à viagem média de autocarro: 3,7 km (Carris, Relatório e Contas 2025) |
| Custos externos evitados por passageiro·km que deixa o carro | alargada | 0,04 | 0,20 | 0,48 | €/pkm | I | Handbook on the external costs of transport (2019), quadros 125 e 115, preços de 2016 × 1,240 (IHPC de Portugal, Eurostat, 2016 → 2025): acidentes 1,41, poluição 0,14–0,86, clima 0,88–1,00, ruído 0,5–1,1 e a montante 0,14–0,26 cêntimos por passageiro·km (tráfego metropolitano denso, de dia); congestionamento em Portugal, outras vias urbanas, 41,1 (perto da capacidade) a 57,7 (acima) cêntimos por veículo·km ÷ 1,7 pessoas por carro. Mínimo: sem congestionamento; central: metade das viagens perto da capacidade; máximo: todas acima |
| Danos em autocarros e carros estacionados por toques nos estreitamentos | alargada | 0,00 | 500,00 | 3 000,00 | €/ano | P | Em toda a rua, nos troços estreitos e nos cruzamentos entre eles; sem dados (NE): o registo de ocorrências pedido à Carris fixa-o; central: um espelho de autocarro por ano (P) |
| Parte dos carros deslocados que encontra lugar a menos de 150 m | alargada | 0,00 | 0,30 | 1,00 |  | P | Há cerca de 780 lugares cartografados a menos de 150 m (appraisal_feasibility.csv): bastam 21 livres (2,7 %) à noite. A ocupação noturna não é conhecida (NE), e a Junta e a EMEL apontam pressão; uma contagem noturna fixa-o |
| Custo anual, para quem passa a estacionar num parque, do tempo a pé até casa | alargada | 65,00 | 195,00 | 390,00 | €/ano | P | Mais 2, 6 ou 12 minutos por dia, 365 dias, ao valor do tempo de lazer (5,34 €/h, como walk_cost); a distância ao parque mais próximo com avença não é conhecida (NE) |
| Parte do preço do parque que é uma transferência: o parque tem lugares vagos | alargada | 0,00 | 0,50 | 1,00 |  | P | A ocupação dos parques perto não é conhecida (NE). Em 2025 a Câmara abriu 3 500 lugares noturnos em parques da EMEL e da Telpark (Observador, 20/03/2025), sinal de capacidade livre à noite. Com lugares vagos, a avença é uma transferência para o operador do parque e fica fora das contas da sociedade (EAV 2021-2027; DfT TAG A1.3: as tarifas de estacionamento são transferências entre utilizadores e operadores), e só o tempo a pé é custo; num parque cheio, o preço mede o custo de oportunidade do lugar. A EMEL pode dar a ocupação |
| Custo anual, para quem estaciona perto, de procurar e andar mais | alargada | 65,00 | 130,00 | 260,00 | €/ano | P | Mais 2, 4 ou 8 minutos por dia (pressuposto: o tempo a pé não foi medido), 365 dias, ao valor do tempo de lazer (5,34 €/h, como no mínimo do custo de estacionar noutro sítio) |
| Acalmia de tráfego, se a velocidade subir na faixa mais larga | alargada | 0,00 | 5 000,00 | 20 000,00 | € | P | Pressuposto: uma faixa mais larga convida a ir mais depressa; passadeiras sobrelevadas ou outras medidas, se a medição antes e depois o mostrar. Não se encontrou um preço unitário público |

| medido nas tabelas do caso | mínimo | central | máximo |
| --- | ---: | ---: | ---: |
| Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 5,6 | 14,5 | 23,9 |
| Opção B: parte do excesso que pode remover | 0,42 | 0,73 | 1,00 |
| Opção C: parte do excesso que pode remover | 0,28 | 0,28 | 0,60 |
| Opção A: parte do excesso que pode remover | 0,20 | 0,52 | 0,52 |
| Opção D: parte do excesso que pode remover | 0,48 | 0,78 | 1,00 |
| Opção E: parte do excesso que pode remover | 0,42 | 0,73 | 1,00 |
| Opção G: parte do excesso que pode remover | 0,42 | 0,73 | 1,00 |
| Opção H: parte do excesso que pode remover | 0,28 | 0,28 | 0,60 |
| Autocarros na rua na ponta, por dia útil (horário) | 18 | 18 | 18 |
| Dias úteis por ano (sem feriados) | 251 | 251 | 251 |
| Opção B: metros de estacionamento retirados | 117,5 | 117,5 | 117,5 |
| Opção C: metros de estacionamento retirados | 54,0 | 54,0 | 54,0 |
| Opção A: metros de estacionamento retirados | 35,5 | 35,5 | 35,5 |
| Opção D: metros de estacionamento retirados | 89,5 | 89,5 | 89,5 |
| Opção E: metros de estacionamento retirados | 117,5 | 117,5 | 117,5 |
| Opção G: metros de estacionamento retirados | 117,5 | 117,5 | 117,5 |
| Opção H: metros de estacionamento retirados | 54,0 | 54,0 | 54,0 |
| Opção B: passagens por ano na ponta, com a opção em vigor | 4 518 | 4 518 | 4 518 |
| Opção B: passagens por ano fora da ponta, com a opção em vigor | 36 694 | 36 694 | 36 694 |
| Opção C: passagens por ano na ponta, com a opção em vigor | 4 518 | 4 518 | 4 518 |
| Opção C: passagens por ano fora da ponta, com a opção em vigor | 36 694 | 36 694 | 36 694 |
| Opção A: passagens por ano na ponta, com a opção em vigor | 4 518 | 4 518 | 4 518 |
| Opção A: passagens por ano fora da ponta, com a opção em vigor | 36 694 | 36 694 | 36 694 |
| Opção D: passagens por ano na ponta, com a opção em vigor | 4 518 | 4 518 | 4 518 |
| Opção D: passagens por ano fora da ponta, com a opção em vigor | 36 694 | 36 694 | 36 694 |
| Opção E: passagens por ano na ponta, com a opção em vigor | 4 518 | 4 518 | 4 518 |
| Opção E: passagens por ano fora da ponta, com a opção em vigor | 23 343 | 23 343 | 23 343 |
| Opção G: passagens por ano na ponta, com a opção em vigor | 4 518 | 4 518 | 4 518 |
| Opção G: passagens por ano fora da ponta, com a opção em vigor | 4 016 | 4 016 | 4 016 |
| Opção H: passagens por ano na ponta, com a opção em vigor | 4 518 | 4 518 | 4 518 |
| Opção H: passagens por ano fora da ponta, com a opção em vigor | 4 016 | 4 016 | 4 016 |
| Passagens por ano (horário de um dia útil, um sábado e um domingo) | 41 212 | 41 212 | 41 212 |
| Quilómetros que os autocarros ainda percorrem depois da rua (média por passagem) | 5,83 | 5,83 | 5,83 |
| Intervalo entre autocarros da mesma carreira, na ponta (min) | 17,42 | 17,42 | 17,42 |
| Intervalo entre autocarros da mesma carreira, fora da ponta (min) | 18,59 | 18,59 | 18,59 |
| Parte das passagens na ponta que se cruza com um autocarro em sentido contrário, além do acaso | 0,10 | 0,10 | 0,10 |
| Encontros fora da ponta face à ponta, no cruzamento onde os autocarros se encontram | 0,12 | 0,12 | 0,12 |

### Resultados

**Núcleo** (o atraso medido na ponta, com os valores unitários do núcleo):

| opção | benefício/ano | estacionamento e fiscalização/ano | obra | VAL (10 anos, 5%) | benefício/custo | VAL a 3% | VAL a 7% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| B | 2 600 € | 10 100 € | 1 800 € | −63 900 € | 0,24 | −70 600 € | −58 200 € |
| C | 990 € | 4 700 € | 870 € | −30 900 € | 0,21 | −34 200 € | −28 200 € |
| A | 1 800 € | 3 100 € | 780 € | −11 100 € | 0,57 | −12 200 € | −10 200 € |
| D | 2 700 € | 7 700 € | 1 600 € | −42 500 € | 0,34 | −46 800 € | −38 700 € |
| E | 2 300 € | 6 000 € | 2 400 € | −32 400 € | 0,36 | −35 600 € | −29 600 € |
| G | 2 300 € | 5 100 € | 2 400 € | −25 100 € | 0,42 | −27 500 € | −23 000 € |
| H | 880 € | 2 900 € | 1 200 € | −17 100 € | 0,29 | −18 800 € | −15 700 € |

**Camada alargada** (o núcleo e os mecanismos ainda não medidos), valores centrais por ano:

| opção | tempo dos passageiros | quem embarca depois da rua | Carris | carros retidos | novos passageiros | custos externos (viagens tiradas ao carro, menos as voltas à procura de lugar) | danos evitados | benefício/ano | estacionamento e fiscalização/ano | obra | VAL | benefício/custo |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| B | 5 800 € | 3 000 € | 930 € | 170 € | 0 € | −100 € | 390 € | 10 200 € | 6 800 € | 6 800 € | 20 700 € | 1,33 |
| C | 3 000 € | 1 600 € | 480 € | 90 € | 0 € | −40 € | 200 € | 5 300 € | 3 100 € | 5 900 € | 11 600 € | 1,37 |
| A | 3 500 € | 1 800 € | 560 € | 100 € | 0 € | 20 € | 230 € | 6 200 € | 2 000 € | 5 800 € | 28 000 € | 2,24 |
| D | 6 000 € | 3 100 € | 960 € | 180 € | 0 € | −30 € | 400 € | 10 600 € | 5 100 € | 6 600 € | 37 200 € | 1,76 |
| E | 4 600 € | 2 400 € | 710 € | 130 € | 0 € | 10 € | 230 € | 8 100 € | 4 300 € | 7 400 € | 23 500 € | 1,56 |
| G | 3 600 € | 1 900 € | 480 € | 90 € | 10 € | 0 € | 70 € | 6 100 € | 3 700 € | 7 400 € | 11 700 € | 1,31 |
| H | 1 800 € | 980 € | 250 € | 50 € | 0 € | 10 € | 40 € | 3 100 € | 2 200 € | 6 200 € | 1 300 € | 1,05 |

### Valor pelo dinheiro

Duas convenções para a mesma conta. O EAV divide todos os benefícios por todos os custos, com o valor dos lugares perdidos nos custos. O DfT conta os lugares perdidos como um prejuízo de quem os usa, abatido aos benefícios, e divide pelo que paga o orçamento público (obra, fiscalização); as suas categorias são: muito alto a partir de 4, alto de 2 a 4, médio de 1,5 a 2, baixo de 1 a 1,5, fraco de 0 a 1, muito fraco abaixo de 0. O VAL é o mesmo nas duas: é ele que decide. A razão do DfT sobe muito quando a obra é barata, por isso não se lê sozinha; e o próprio DfT diz que a categoria se ajusta pelo que não tem preço.

| camada | opção | VAL | benefício/custo (EAV) | benefício/custo para o orçamento (DfT) | categoria (DfT) |
| --- | --- | ---: | ---: | ---: | --- |
| núcleo | B | −63 900 € | 0,24 | −28,09 | muito fraco |
| núcleo | C | −30 900 € | 0,21 | −28,23 | muito fraco |
| núcleo | A | −11 100 € | 0,57 | −11,32 | muito fraco |
| núcleo | D | −42 500 € | 0,34 | −20,67 | muito fraco |
| núcleo | E | −32 400 € | 0,36 | −2,08 | muito fraco |
| núcleo | G | −25 100 € | 0,42 | −1,38 | muito fraco |
| núcleo | H | −17 100 € | 0,29 | −0,88 | muito fraco |
| alargada | B | 20 700 € | 1,33 | 3,87 | alto |
| alargada | C | 11 600 € | 1,37 | 2,92 | alto |
| alargada | A | 28 000 € | 2,24 | 5,74 | muito alto |
| alargada | D | 37 200 € | 1,76 | 6,34 | muito alto |
| alargada | E | 23 500 € | 1,56 | 2,52 | alto |
| alargada | G | 11 700 € | 1,31 | 1,76 | médio |
| alargada | H | 1 300 € | 1,05 | 1,09 | baixo |

### Do núcleo à camada alargada, mecanismo a mecanismo

Quanto acrescenta cada mecanismo ao VAL, ligado um de cada vez por esta ordem, a valores centrais. Mostra em que assenta o resultado da camada alargada: é aí que estão os pressupostos a confirmar.

| passo | B | C | A | D | E | G | H |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| VAL do núcleo | −63 900 € | −30 900 € | −11 100 € | −42 500 € | −32 400 € | −25 100 € | −17 100 € |
| Tempo fora da ponta e ao fim de semana | +12 500 € | +4 800 € | +8 900 € | +13 400 € | +7 900 € | +1 400 € | +520 € |
| Fiabilidade: o atraso imprevisto | +8 100 € | +3 100 € | +5 700 € | +8 700 € | +6 400 € | +4 900 € | +1 900 € |
| Ligações ao comboio e ao metro | +4 700 € | +1 800 € | +3 300 € | +5 100 € | +3 700 € | +2 900 € | +1 100 € |
| Carros retidos atrás dos autocarros | +1 200 € | +450 € | +820 € | +1 200 € | +890 € | +600 € | +230 € |
| Autocarros retidos por ligeiros, furgões e pesados em sentido contrário | +8 900 € | +10 500 € | 0 € | +7 100 € | +7 000 € | +5 300 € | +6 300 € |
| Quem embarca depois da rua: atrasos e autocarros em grupo | +24 500 € | +13 000 € | +15 000 € | +25 200 € | +19 600 € | +15 100 € | +8 000 € |
| Novos passageiros e viagens tiradas ao carro | +1 500 € | +750 € | +870 € | +1 500 € | +1 200 € | +930 € | +470 € |
| Danos por toques | +3 000 € | +1 500 € | +1 800 € | +3 100 € | +1 800 € | +550 € | +280 € |
| Lugares livres perto para os carros deslocados | +19 000 € | +8 700 € | +5 700 € | +14 400 € | +9 300 € | +7 600 € | +3 500 € |
| Tempo a pé de quem passa a estacionar num parque | −20 300 € | −9 300 € | −6 100 € | −15 400 € | −9 900 € | −8 100 € | −3 700 € |
| Voltas à procura de lugar (custos externos) | −2 200 € | −1 000 € | −670 € | −1 700 € | −1 100 € | −890 € | −410 € |
| Avença paga a um parque com lugares vagos: transferência | +28 900 € | +13 300 € | +8 700 € | +22 000 € | +14 100 € | +11 500 € | +5 300 € |
| Acalmia de tráfego | −5 000 € | −5 000 € | −5 000 € | −5 000 € | −5 000 € | −5 000 € | −5 000 € |
| **VAL da camada alargada** | **20 700 €** | **11 600 €** | **28 000 €** | **37 200 €** | **23 500 €** | **11 700 €** | **1 300 €** |

### Incerteza

Simulação de Monte Carlo com 20 000 sorteios (semente fixa); os mesmos sorteios servem todas as opções. O excesso medido e a parte dele que cada opção remove vêm, juntos, das reamostragens de dias inteiros da medição (delay_replicates.csv): cada sorteio toma uma, e a incerteza do troço, dos seus pedaços e de cada sentido passa inteira. Que cruzamentos contam é uma só incerteza, a mesma para todas as opções. Os outros valores seguem distribuições PERT entre o mínimo, o valor central e o máximo.

| camada | opção | VAL P10 | VAL mediano | VAL P90 | probabilidade de VAL > 0 | probabilidade de ser a melhor escolha, contando com não fazer nada |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| núcleo | B | −160 500 € | −86 100 € | −37 300 € | 0% | 0% |
| núcleo | C | −73 600 € | −39 300 € | −16 500 € | 1% | 0% |
| núcleo | A | −42 200 € | −19 300 € | −2 800 € | 6% | 5% |
| núcleo | D | −116 600 € | −59 900 € | −21 800 € | 1% | 0% |
| núcleo | E | −87 000 € | −47 400 € | −19 200 € | 1% | 0% |
| núcleo | G | −73 600 € | −38 400 € | −12 600 € | 3% | 2% |
| núcleo | H | −42 000 € | −23 800 € | −9 000 € | 2% | 1% |
| alargada | B | −47 200 € | 21 100 € | 106 200 € | 65% | 9% |
| alargada | C | −20 800 € | 16 900 € | 66 600 € | 70% | 3% |
| alargada | A | −5 000 € | 26 000 € | 68 100 € | 85% | 25% |
| alargada | D | −20 700 € | 37 900 € | 114 900 € | 79% | 48% |
| alargada | E | −28 800 € | 18 400 € | 81 900 € | 68% | 4% |
| alargada | G | −33 500 € | 2 000 € | 48 000 € | 53% | 0% |
| alargada | H | −24 900 € | −2 900 € | 24 600 € | 44% | 0% |

### O que teria de mudar

Para cada opção, o valor de cada entrada que poria o VAL a zero, mantendo as outras no valor central (— : nenhum valor possível o faz).

| camada | opção | entrada | valor central | valor de inversão | dentro do intervalo testado? |
| --- | --- | --- | ---: | ---: | --- |
| núcleo | B | Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 14,50 | 59,20 | ✗ |
| núcleo | B | Opção B: parte do excesso que pode remover | 0,73 | — | ✗ |
| núcleo | B | Passageiros a bordo, na ponta da tarde | 20,00 | 93,51 | ✗ |
| núcleo | B | Ocupação dos lugares retirados | 0,95 | 0,21 | ✗ |
| núcleo | B | Preço anual de estacionar noutro sítio, para quem perde o lugar | 555,60 | 124,89 | ✗ |
| núcleo | C | Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 14,50 | 70,43 | ✗ |
| núcleo | C | Opção C: parte do excesso que pode remover | 0,28 | — | ✗ |
| núcleo | C | Passageiros a bordo, na ponta da tarde | 20,00 | 111,98 | ✗ |
| núcleo | C | Ocupação dos lugares retirados | 0,95 | 0,17 | ✗ |
| núcleo | C | Preço anual de estacionar noutro sítio, para quem perde o lugar | 555,60 | 102,06 | ✗ |
| núcleo | A | Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 14,50 | 25,44 | ✗ |
| núcleo | A | Opção A: parte do excesso que pode remover | 0,52 | 0,90 | ✗ |
| núcleo | A | Passageiros a bordo, na ponta da tarde | 20,00 | 37,99 | ✗ |
| núcleo | A | Ocupação dos lugares retirados | 0,95 | 0,53 | ✗ |
| núcleo | A | Preço anual de estacionar noutro sítio, para quem perde o lugar | 555,60 | 308,00 | ✓ |
| núcleo | D | Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 14,50 | 42,12 | ✗ |
| núcleo | D | Opção D: parte do excesso que pode remover | 0,78 | — | ✗ |
| núcleo | D | Passageiros a bordo, na ponta da tarde | 20,00 | 65,42 | ✗ |
| núcleo | D | Ocupação dos lugares retirados | 0,95 | 0,31 | ✗ |
| núcleo | D | Preço anual de estacionar noutro sítio, para quem perde o lugar | 555,60 | 179,91 | ✗ |
| núcleo | E | Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 14,50 | 39,99 | ✗ |
| núcleo | E | Opção E: parte do excesso que pode remover | 0,73 | — | ✗ |
| núcleo | E | Passageiros a bordo, na ponta da tarde | 20,00 | 61,92 | ✗ |
| núcleo | E | Ocupação dos lugares retirados | 0,95 | 0,19 | ✗ |
| núcleo | E | Preço anual de estacionar noutro sítio, para quem perde o lugar | 555,60 | 109,05 | ✗ |
| núcleo | E | Opção E: parte do valor do lugar perdida das 7h às 20h nos dias úteis | 0,55 | 0,11 | ✗ |
| núcleo | E | Fiscalização a mais de uma proibição por horas | 1 000,00 | — | ✗ |
| núcleo | G | Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 14,50 | 34,23 | ✗ |
| núcleo | G | Opção G: parte do excesso que pode remover | 0,73 | — | ✗ |
| núcleo | G | Passageiros a bordo, na ponta da tarde | 20,00 | 52,44 | ✗ |
| núcleo | G | Ocupação dos lugares retirados | 0,95 | 0,23 | ✗ |
| núcleo | G | Preço anual de estacionar noutro sítio, para quem perde o lugar | 555,60 | 133,28 | ✗ |
| núcleo | G | Opções G e H: parte do valor do lugar perdida das 16h às 20h nos dias úteis | 0,45 | 0,11 | ✗ |
| núcleo | G | Fiscalização a mais de uma proibição por horas | 1 000,00 | — | ✗ |
| núcleo | H | Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 14,50 | 49,30 | ✗ |
| núcleo | H | Opção H: parte do excesso que pode remover | 0,28 | 0,95 | ✗ |
| núcleo | H | Passageiros a bordo, na ponta da tarde | 20,00 | 77,23 | ✗ |
| núcleo | H | Ocupação dos lugares retirados | 0,95 | — | ✗ |
| núcleo | H | Preço anual de estacionar noutro sítio, para quem perde o lugar | 555,60 | — | ✗ |
| núcleo | H | Opções G e H: parte do valor do lugar perdida das 16h às 20h nos dias úteis | 0,45 | — | ✗ |
| núcleo | H | Fiscalização a mais de uma proibição por horas | 1 000,00 | — | ✗ |
| alargada | B | Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 14,50 | 10,92 | ✓ |
| alargada | B | Opção B: parte do excesso que pode remover | 0,73 | 0,51 | ✓ |
| alargada | B | Passageiros a bordo, na ponta da tarde | 20,00 | 11,26 | ✗ |
| alargada | B | Ocupação dos lugares retirados | 0,95 | — | ✗ |
| alargada | B | Preço anual de estacionar noutro sítio, para quem perde o lugar | 555,60 | 953,79 | ✓ |
| alargada | B | Excesso por passagem fora da ponta (todos os dias) | 1,80 | 0,57 | ✓ |
| alargada | B | Parte dos carros deslocados que encontra lugar a menos de 150 m | 0,30 | — | ✗ |
| alargada | C | Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 14,50 | 10,63 | ✓ |
| alargada | C | Opção C: parte do excesso que pode remover | 0,28 | 0,16 | ✗ |
| alargada | C | Passageiros a bordo, na ponta da tarde | 20,00 | 10,52 | ✗ |
| alargada | C | Ocupação dos lugares retirados | 0,95 | — | ✗ |
| alargada | C | Preço anual de estacionar noutro sítio, para quem perde o lugar | 555,60 | 1 042,50 | ✓ |
| alargada | C | Excesso por passagem fora da ponta (todos os dias) | 1,80 | 0,46 | ✓ |
| alargada | C | Parte dos carros deslocados que encontra lugar a menos de 150 m | 0,30 | — | ✗ |
| alargada | A | Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 14,50 | 6,40 | ✓ |
| alargada | A | Opção A: parte do excesso que pode remover | 0,52 | 0,23 | ✓ |
| alargada | A | Passageiros a bordo, na ponta da tarde | 20,00 | 0,38 | ✗ |
| alargada | A | Ocupação dos lugares retirados | 0,95 | — | ✗ |
| alargada | A | Preço anual de estacionar noutro sítio, para quem perde o lugar | 555,60 | 2 338,09 | ✗ |
| alargada | A | Excesso por passagem fora da ponta (todos os dias) | 1,80 | — | ✗ |
| alargada | A | Parte dos carros deslocados que encontra lugar a menos de 150 m | 0,30 | — | ✗ |
| alargada | D | Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 14,50 | 8,22 | ✓ |
| alargada | D | Opção D: parte do excesso que pode remover | 0,78 | 0,40 | ✗ |
| alargada | D | Passageiros a bordo, na ponta da tarde | 20,00 | 4,77 | ✗ |
| alargada | D | Ocupação dos lugares retirados | 0,95 | — | ✗ |
| alargada | D | Preço anual de estacionar noutro sítio, para quem perde o lugar | 555,60 | 1 495,37 | ✓ |
| alargada | D | Excesso por passagem fora da ponta (todos os dias) | 1,80 | — | ✗ |
| alargada | D | Parte dos carros deslocados que encontra lugar a menos de 150 m | 0,30 | — | ✗ |
| alargada | E | Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 14,50 | 9,36 | ✓ |
| alargada | E | Opção E: parte do excesso que pode remover | 0,73 | 0,42 | ✗ |
| alargada | E | Passageiros a bordo, na ponta da tarde | 20,00 | 8,83 | ✗ |
| alargada | E | Ocupação dos lugares retirados | 0,95 | — | ✗ |
| alargada | E | Preço anual de estacionar noutro sítio, para quem perde o lugar | 555,60 | 1 481,39 | ✓ |
| alargada | E | Opção E: parte do valor do lugar perdida das 7h às 20h nos dias úteis | 0,55 | — | ✗ |
| alargada | E | Fiscalização a mais de uma proibição por horas | 1 000,00 | 4 045,37 | ✓ |
| alargada | E | Excesso por passagem fora da ponta (todos os dias) | 1,80 | — | ✗ |
| alargada | E | Parte dos carros deslocados que encontra lugar a menos de 150 m | 0,30 | — | ✗ |
| alargada | G | Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 14,50 | 11,14 | ✓ |
| alargada | G | Opção G: parte do excesso que pode remover | 0,73 | 0,52 | ✓ |
| alargada | G | Passageiros a bordo, na ponta da tarde | 20,00 | 14,44 | ✓ |
| alargada | G | Ocupação dos lugares retirados | 0,95 | — | ✗ |
| alargada | G | Preço anual de estacionar noutro sítio, para quem perde o lugar | 555,60 | 1 119,45 | ✓ |
| alargada | G | Opções G e H: parte do valor do lugar perdida das 16h às 20h nos dias úteis | 0,45 | 0,68 | ✓ |
| alargada | G | Fiscalização a mais de uma proibição por horas | 1 000,00 | 2 517,55 | ✓ |
| alargada | G | Excesso por passagem fora da ponta (todos os dias) | 1,80 | — | ✗ |
| alargada | G | Parte dos carros deslocados que encontra lugar a menos de 150 m | 0,30 | — | ✗ |
| alargada | H | Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 14,50 | 13,78 | ✓ |
| alargada | H | Opção H: parte do excesso que pode remover | 0,28 | 0,26 | ✗ |
| alargada | H | Passageiros a bordo, na ponta da tarde | 20,00 | 18,79 | ✓ |
| alargada | H | Ocupação dos lugares retirados | 0,95 | — | ✗ |
| alargada | H | Preço anual de estacionar noutro sítio, para quem perde o lugar | 555,60 | 693,35 | ✓ |
| alargada | H | Opções G e H: parte do valor do lugar perdida das 16h às 20h nos dias úteis | 0,45 | 0,51 | ✓ |
| alargada | H | Fiscalização a mais de uma proibição por horas | 1 000,00 | 1 170,38 | ✓ |
| alargada | H | Excesso por passagem fora da ponta (todos os dias) | 1,80 | 0,40 | ✓ |
| alargada | H | Parte dos carros deslocados que encontra lugar a menos de 150 m | 0,30 | 0,14 | ✓ |

Entradas que mais mudam o VAL da opção D na camada alargada (do mínimo ao máximo de cada uma):

| entrada | VAL no mínimo | VAL no máximo |
| --- | ---: | ---: |
| Excesso por passagem fora da ponta (todos os dias) | 6 300 € | 155 000 € |
| Excesso de tempo por passagem na ponta (s, intervalo de 90%) | −15 300 € | 94 400 € |
| Preço anual de estacionar noutro sítio, para quem perde o lugar | 48 700 € | −23 900 € |
| Parte do atraso que o passageiro não pode prever (um autocarro retido por outro) | 6 700 € | 77 800 € |
| Valor do tempo de um passageiro | 10 600 € | 59 300 € |
| Parte do preço do parque que é uma transferência: o parque tem lugares vagos | 15 200 € | 59 200 € |
| Passageiros a bordo, na ponta da tarde | 20 300 € | 61 600 € |
| Opção D: parte do excesso que pode remover | 7 900 € | 47 700 € |

### O que vale a pena medir

Quanto vale saber cada entrada antes de decidir, em valor atual (valor esperado da informação perfeita parcial, da simulação da camada alargada): só conta o que pode mudar a decisão. Saber tudo valeria cerca de 9 800 €.

| entrada | valor de saber antes de decidir |
| --- | ---: |
| Excesso de tempo por passagem na ponta (s, intervalo de 90%) | 3 600 € |
| Excesso por passagem fora da ponta (todos os dias) | 2 200 € |
| Parte do preço do parque que é uma transferência: o parque tem lugares vagos | 320 € |
| Preço anual de estacionar noutro sítio, para quem perde o lugar | 110 € |
| Parte dos carros deslocados que encontra lugar a menos de 150 m | 110 € |

### Cenários

VAL de cada opção em cenários com nome. Prudente: cada mecanismo da camada alargada ainda não medido, e o crescimento do rendimento, no extremo do seu intervalo menos favorável à opção, todos ao mesmo tempo, com os valores do núcleo nos centrais; favorável: no extremo oposto. É um limite, não uma probabilidade. A simulação mostra como o resultado se espalha pelos intervalos dados; para os valores pressupostos, esses intervalos são juízos, não frequências observadas.

| opção | núcleo, 10 anos | núcleo, parques com lugares vagos, 10 anos | núcleo, com lugar livre perto, 10 anos | prudente, 10 anos | central, 10 anos | favorável, 10 anos | núcleo, 20 anos | central, 20 anos |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| B | −63 900 € | −10 400 € | −760 € | −145 400 € | 20 700 € | 874 600 € | −106 100 € | 39 200 € |
| C | −30 900 € | −6 300 € | −1 900 € | −79 300 € | 11 600 € | 532 700 € | −51 300 € | 23 400 € |
| A | −11 100 € | 5 100 € | 8 000 € | −48 700 € | 28 000 € | 456 600 € | −18 100 € | 50 800 € |
| D | −42 500 € | −1 700 € | 5 600 € | −108 600 € | 37 200 € | 877 300 € | −70 100 € | 66 700 € |
| E | −32 400 € | −6 200 € | −1 500 € | −81 500 € | 23 500 € | 600 600 € | −52 200 € | 44 900 € |
| G | −25 100 € | −3 700 € | 190 € | −68 500 € | 11 700 € | 257 500 € | −39 900 € | 25 200 € |
| H | −17 100 € | −7 300 € | −5 500 € | −48 000 € | 1 300 € | 153 700 € | −27 400 € | 6 900 € |

### Quem ganha e quem perde (camada alargada, valores centrais, por ano)

Em euros por ano; positivo é ganho, negativo é perda.

| grupo | B | C | A | D | E | G | H |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Viagens de passageiros com a opção em vigor (por ano) | 530 688 | 530 688 | 530 688 | 530 688 | 370 476 | 138 552 | 138 552 |
| Segundos poupados por viagem de passageiro | 3,0 | 1,5 | 1,8 | 3,1 | 3,4 | 7,0 | 3,6 |
| Lugares retirados | 21 | 10 | 6 | 16 | 21 | 21 | 10 |
| Passageiros dos autocarros: tempo | 5 800 € | 3 000 € | 3 500 € | 6 000 € | 4 600 € | 3 600 € | 1 800 € |
| Carris: horas de autocarro | 930 € | 480 € | 560 € | 960 € | 710 € | 480 € | 250 € |
| Quem embarca depois da rua: atrasos e autocarros em grupo | 3 000 € | 1 600 € | 1 800 € | 3 100 € | 2 400 € | 1 900 € | 980 € |
| Quem segue de carro atrás de um autocarro | 170 € | 90 € | 100 € | 180 € | 130 € | 90 € | 50 € |
| Novos passageiros | 0 € | 0 € | 0 € | 0 € | 0 € | 10 € | 0 € |
| Toda a gente: custos externos das viagens que deixam o carro | 180 € | 90 € | 110 € | 190 € | 140 € | 110 € | 60 € |
| Toda a gente: custos externos das voltas à procura de lugar | −280 € | −130 € | −80 € | −210 € | −140 € | −110 € | −50 € |
| Carris e donos de carros: danos evitados | 390 € | 200 € | 230 € | 400 € | 230 € | 70 € | 40 € |
| Quem estaciona na rua | −10 300 € | −4 700 € | −3 100 € | −7 900 € | −5 000 € | −4 100 € | −1 900 € |
| Parques de estacionamento: avenças pagas por quem é deslocado (transferência) | 3 600 € | 1 600 € | 1 100 € | 2 700 € | 1 700 € | 1 400 € | 650 € |
| Câmara e EMEL: obra e fiscalização | −930 € | −780 € | −760 € | −900 € | −2 000 € | −2 000 € | −1 800 € |

## O que não tem preço

Efeitos que as contas não medem em dinheiro, ou só em parte: ++ melhora muito · + melhora · 0 não muda · − piora · −− piora muito · ? depende, ou não se sabe. Os pesos entre eles são da Câmara: não se dão.

| critério | indicador | B | C | A | D | E | G | H | grau | porquê |
| --- | --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- | --- |
| Fiabilidade da viagem de autocarro (o stress de não saber quando se chega) | Dispersão do tempo de passagem; impasses por semana | ++ | + | + | ++ | + | + | + | I | Sem o estacionamento de um lado, dois autocarros cruzam-se sem esperar (6,91 m livres; precisam de 5,80 m com espelhos): acabam os impasses e o tempo perdido no cruzamento com a R. Cor. Marques Leitão. B em toda a rua e a toda a hora; C só no troço mais longo; A só em B1, à entrada sudoeste, onde os autocarros para sudoeste esperam pelos que saem da paragem 11315; D em B1 e B2; E, G e H só nas horas em que vigoram. |
| Acesso ao comboio e ao metro | Ligações perdidas em Entrecampos, no Oriente e no Campo Grande | + | + | + | + | + | + | + | I | A 744 liga a rua à Estação de Entrecampos (cerca de 12 min) e à Gare do Oriente (cerca de 14 min); a 46B ao Campo Grande e a Entrecampos. Um comboio perdido custa o intervalo até ao seguinte; a camada alargada conta o atraso de quem muda como atraso imprevisto, mas não a confiança de poder contar com a ligação. |
| Qualidade de vida de quem estaciona na rua | Minutos a mais por dia a procurar lugar e a andar; lugares de cargas e de pessoas com mobilidade reduzida | −− | − | − | −− | − | − | − | I | Cerca de 21 lugares em B, E e G; 16 em D; 10 em C e H; 6 em A; nas opções por horas, só nessas horas. O custo em dinheiro está nas contas; aqui fica o resto: a incerteza de encontrar lugar, as cargas e descargas, quem tem mobilidade reduzida. |
| Ruído e ar na rua | Paragens, recuos e arranques de autocarros com o motor ligado; carros a circular à procura de lugar | + | + | + | + | + | + | + | P | Menos paragens, recuos e arranques de autocarros numa rua estreita, com prédios dos dois lados; do outro lado, mais carros às voltas à procura de lugar se não houver lugares livres perto. A camada alargada conta os custos externos das viagens tiradas ao carro; o ruído na própria rua não tem medição. |
| Segurança | Toques e manobras de recuo; velocidade; visibilidade nos cruzamentos | ? | ? | ? | ? | ? | ? | ? | P | Acabam os toques entre autocarros e carros estacionados e as manobras de recuo, e vê-se melhor quem atravessa; mas uma faixa mais larga convida a ir mais depressa (a camada alargada inclui medidas de acalmia). O efeito líquido só se sabe medindo a velocidade e os incidentes antes e depois. |
| Acesso de veículos de socorro | Veículos de socorro retidos na rua | + | + | + | + | + | + | + | NE | Uma ambulância ou um pronto-socorro também não cruza um autocarro em 4,90 m. A paragem seguinte chama-se Bombeiros Alvalade, mas não se verificou se os veículos do Regimento de Sapadores Bombeiros ou do INEM usam a rua. |
| Referência municipal de desenho de rua | Largura livre face ao perfil do manual (6,80 m entre faixas de estacionamento) | ++ | + | + | + | + | + | + | D | Com estacionamento só de um lado, a largura livre passa a 6,91 m, acima dos 6,80 m do manual: em toda a rua em B, só no troço mais longo em C, só em B1 em A, em B1 e B2 em D, e só nas horas em que vigoram em E, G e H. |
| Quem ganha e quem perde | Viagens de passageiros por ano face a lugares retirados | ? | ? | ? | ? | ? | ? | ? | I | Os ganhos repartem-se por cerca de meio milhão de viagens de passageiros por ano, muitas de quem não tem carro; a perda concentra-se em cerca de 21 lugares. Quanto pesa cada grupo é uma escolha da Câmara: o quadro de quem ganha e quem perde dá os números. |
| Reversibilidade | Custo e tempo de desfazer | + | + | + | + | + | + | + | I | Sinais e tinta: qualquer opção se desfaz em dias e por pouco dinheiro. |

## Uma alternativa a estudar

Um espaço de cruzamento: o estacionamento de um lado retirado em cerca de 20 m a meio do troço B2, onde um autocarro se desvia para o outro passar: retira cerca de 4 lugares e custa, com eles, cerca de 15 500 € em valor atual. O efeito depende da geometria e não se pode estimar com estes dados; paga-se se poupar 9,4 horas de autocarro por ano: 7,5 s por passagem na ponta, ou 0,8 s por passagem a qualquer hora, quando o excesso medido na ponta nos troços onde atua é de cerca de 4 s.

## O que falta saber

O que falta saber, e o que mais mudaria estas conclusões:

- A ocupação do estacionamento nas ruas vizinhas não foi encontrada: não se sabe se os carros deslocados têm lugar perto.
- O atraso medido vem de um arquivo de terceiros que, em 2026, guardou uma cópia do feed a cada 8 a 45 minutos, em vez de 3 a 4 em 2025: o valor de 2026 não informa. Os registos de passagem pedidos à Carris (Lei n.º 26/2016) e os dados da PGIL pedidos à Câmara mostrariam o atraso atual.
- O tempo fora da ponta, os carros retidos, a fiabilidade, as ligações ao comboio, os novos passageiros e os danos só entram na camada alargada, com valores pressupostos até serem medidos; a segurança, o acesso de emergência e a qualidade de vida ficam nos critérios sem preço.
- Na plataforma Na Minha Rua, a Rua Ricardo Jorge tem a maior densidade de queixas de estacionamento abusivo das 25 ruas da zona (2,9 por 100 m, de maio de 2017 a maio de 2026), mas são apenas 6: um sinal, não uma prova.

## Conclusões

1. No núcleo (o atraso medido na ponta, com valores unitários: 4 inferidos e 11 pressupostos), nenhuma opção compensa os lugares que retira: a de menor perda é a A (VAL de −11 100 €, benefício/custo 0,57, probabilidade de VAL > 0 de 6%).
2. O núcleo conta por inteiro o preço de estacionar noutro sítio, como se os parques perto estivessem cheios: a sua ocupação não é conhecida. Se tiverem lugares vagos, esse preço é uma transferência e o VAL da opção A no núcleo passa a 5 100 €.
3. O núcleo admite também que nenhum carro deslocado encontra lugar livre perto e que todos pagam um lugar noutro sítio: a ocupação noturna das ruas vizinhas não é conhecida. Se todos encontrarem lugar perto e perderem só o tempo de o procurar e de andar (130 € por ano, pressuposto), o VAL no núcleo passa a positivo em A (8 000 €), D (5 600 €) e G (190 €).
4. Para a opção A compensar no núcleo, seria preciso, por exemplo, um excesso de 25,4 s por passagem (medido: 14,5 s, até 23,9 s); ou que um lugar valesse no máximo 310 € por ano a quem o perde (central: 560 €).
5. Juntando os mecanismos que a medição ainda não vê, com valores não medidos (4 documentados, 8 inferidos e 11 pressupostos), a opção de maior VAL esperado, a D, compensa: VAL esperado de 43 200 € (37 200 € a valores centrais), benefício/custo 1,76, positivo em 79% das simulações (benefício/custo de cada opção: B 1,33; C 1,37; A 2,24; D 1,76; E 1,56; G 1,31; H 1,05). O resultado assenta sobretudo em quem embarca depois da rua e ainda apanha o atraso, face à estimativa pela conservação do fluxo (+25 200 €, inferido); parte do preço do parque que é uma transferência: o parque tem lugares vagos (+22 000 €, pressuposto) e parte dos carros deslocados que encontra lugar a menos de 150 m (+14 400 €, pressuposto), nenhum medido; e as simulações sorteiam intervalos que, para os valores pressupostos, são juízos, não frequências observadas.
6. O excesso fora da ponta (1,8 s por passagem) não foi medido: deriva do da ponta pela frequência com que os autocarros se encontram fora da ponta no cruzamento (R. Cor. Marques Leitão, 76,2–95,2 m), que não se distingue do acaso (p = 0,251, reamostrando dias inteiros); a medição não exclui que seja 0.
7. O que mais pode mudar a decisão, e por isso mais vale medir: excesso de tempo por passagem na ponta (s, intervalo de 90%); excesso por passagem fora da ponta (todos os dias); parte do preço do parque que é uma transferência: o parque tem lugares vagos.
8. Fora das contas, a opção D melhora: fiabilidade da viagem de autocarro (o stress de não saber quando se chega); acesso ao comboio e ao metro; ruído e ar na rua; acesso de veículos de socorro; referência municipal de desenho de rua; reversibilidade; e piora: qualidade de vida de quem estaciona na rua.
9. A alternativa R (um espaço de cruzamento: o estacionamento de um lado retirado em cerca de 20 m a meio do troço B2, onde um autocarro se desvia para o outro passar) retira cerca de 4 lugares e precisaria de poupar 7,5 s por passagem na ponta, mais do que os cerca de 4 s que o atraso medido guarda nos seus troços: o atraso medido não a paga.
10. Os dados que fecham estas contas: os registos de passagem pedidos à Carris (o atraso de hoje, a qualquer hora, e a sua dispersão), uma contagem noturna dos lugares livres a menos de 150 m, e uma contagem do tráfego na rua.

## Fontes

- Comissão Europeia (2021), Economic Appraisal Vademecum 2021-2027: General Principles and Sector Applications, <https://jaspers.eib.org/LibraryNP/EC%20Reports/Economic%20Appraisal%20Vademecum%202021-2027%20-%20General%20Principles%20and%20Sector%20Applications.pdf>
- Eurostat, Labour cost levels by NACE Rev. 2 activity (lc_lci_lev), Portugal, 2025, <https://ec.europa.eu/eurostat/databrowser/view/lc_lci_lev/default/table>
- Carris, Relatório e Contas 2024, <https://carris.pt/media/ikvdezmc/relat%C3%B3rio-e-contas-carris-2024.pdf>
- EMEL, Plano de Atividades e Orçamento 2026-2029, <https://www.emel.pt/fotos/financeiro/emel_pao_2026-2029_signed_signed_133048145369a6e017b0094.pdf>
- Diário de Notícias, «Ninguém paga mais de 46,30 euros mensais nos parques da EMEL», <https://www.dn.pt/sociedade/ninguem-paga-mais-de-46-30-euros-mensais-nos-parques-da-emel-saiba-porque>
- Observador (20/03/2025), «Câmara de Lisboa disponibiliza 3 500 lugares de estacionamento noturno em parceria com EMEL e Telpark», <https://observador.pt/2025/03/20/camara-de-lisboa-disponibiliza-3-500-lugares-de-estacionamento-noturno-em-parceria-com-emel-e-telpark/>
- Imovirtual, garagens para arrendar em Alvalade (consultado em novembro de 2026), <https://www.imovirtual.com/pt/resultados/arrendar/garagem/lisboa/lisboa/alvalade>
- Junta de Freguesia de Alvalade, Plano de Atividades e Orçamento 2022: manutenção e gestão do espaço público, <https://www.jf-alvalade.pt/wp-content/uploads/manutencaogestaodoespacopublicoequipamentos-pao2022-jfa-web.pdf>
- Decreto Regulamentar n.º 22-A/98, Regulamento de Sinalização do Trânsito, <https://diariodarepublica.pt/dr/detalhe/decreto-regulamentar/22-a-1998-302974>
- Lei n.º 75/2013, de 12 de setembro, Regime Jurídico das Autarquias Locais (Diário da República, 1.ª série, n.º 176/2013)
- Carris, Relatório e Contas 2025, <https://www.carris.pt/media/huxjvfft/relat%C3%B3rio-e-contas-carris-2025_vers%C3%A3o-site.pdf>
- Comissão Europeia, DG MOVE (2019), Handbook on the external costs of transport, versão 2019 – 1.1, CE Delft, <https://op.europa.eu/en/publication-detail/-/publication/9781f65f-8448-11ea-bf12-01aa75ed71a1>
- Eurostat, HICP – índice anual (prc_hicp_aind), Portugal, 2016 e 2025, <https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_aind/default/table>
- RAND Europe e SYSTRA para o Department for Transport (2018), Bus fare and journey time elasticities and diversion factors for all modes, <https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/719278/bus-fare-journey-time-elasticities.pdf>
- Department for Transport (2025), Value for Money Framework, maio de 2025, caixa 5.1, <https://assets.publishing.service.gov.uk/media/682ccabf1be3f53ed5f4534e/value-for-money-framework.pdf>
- Rádio Renascença (15/06/2026), «Banco de Portugal prevê défice de 0,2% este ano e de 0,5% em 2027» (projeções do Boletim Económico de junho de 2026), <https://rr.pt/noticia/economia/2026/06/15/banco-de-portugal-preve-defice-de-02-este-ano-e-de-05-em-2027/474408/>
- Ingvardson, J. B., Nielsen, O. A., Raveau, S. e Nielsen, B. F. (2018), Passenger arrival and waiting time distributions dependent on train service frequency and station characteristics: a smart card data analysis, Transportation Research Part C 90, 292–306, <https://orbit.dtu.dk/en/publications/passenger-arrival-and-waiting-time-distributions-dependent-on-tra/>
- Transport for London, Bus operator league tables (alta frequência: 5 ou mais autocarros por hora, tempo de espera em excesso; baixa frequência: pontualidade), <https://tfl.gov.uk/corporate/publications-and-reports/bus-operator-league-tables>
- Paulley, N. et al. (2006), The demand for public transport: the effects of fares, quality of service, income and car ownership, Transport Policy 13(4), 295–306, <https://doi.org/10.1016/j.tranpol.2005.12.004>
- ISEG – CEsGE para a ANSR (2021), O Impacto Económico e Social da Sinistralidade Rodoviária em Portugal (dados de 2019), secção 5.4 e quadro 5.1, <https://ansr.pt/sites/default/files/noticias-docs/O%20Impacto%20Economico%20e%20Social%20da%20Sinistralidade%20-%20PT.pdf>
- Código da Estrada, art. 18.º (Distância entre veículos), n.os 2 a 4, versão consolidada, <https://diariodarepublica.pt/dr/legislacao-consolidada/decreto-lei/1994-34485875>
- Portaria n.º 135/2020, de 2 de junho, que altera e republica o Regulamento Técnico de Segurança contra Incêndio em Edifícios (Portaria n.º 1532/2008), art. 4.º, n.º 7, e art. 5.º, n.º 1, <https://diariodarepublica.pt/dr/detalhe/portaria/135-2020-134991810>
