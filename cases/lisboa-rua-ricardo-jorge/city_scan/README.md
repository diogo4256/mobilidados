# Lisboa inteira: ruas com autocarros nos dois sentidos

A medição automática da zona (`results/tables/area_streets.csv`), estendida a toda a cidade, com os mesmos
parâmetros do caso (`[area_scan]` em `cities/lisboa.toml`: passo de 3 m, limiar de 5,5 m, referência de 6,5 m)
e só com carreiras de autocarro. As carreiras terminadas em E (elétricos, ascensores da Glória e da Bica,
elevador de Santa Justa, funicular da Graça) ficam de fora.

`city_streets.csv` tem uma linha por rua com pelo menos 45 m de percurso de autocarro (960 ruas), com as
colunas de `area_streets.csv`. A coluna `traffic` (sentido de trânsito) fica vazia: não foi consultada.

## Resultado

* 394 ruas com autocarros nos dois sentidos (`buses_both_directions`).
* 14 delas com largura livre mediana abaixo de 5,80 m (dois autocarros com espelhos de 2,90 m).
* Das 14, só a Rua Ricardo Jorge tem estacionamento dos dois lados (57% do percurso medido); nas outras 13 a
  medição não o encontra.
* Das 34 ruas com estacionamento dos dois lados e menos de 5,5 m livres em pelo menos 30 m, três têm autocarros
  nos dois sentidos: Rua Ricardo Jorge (117 m), Rua de São Bento (63 m) e Rua dos Lusíadas (63 m).

A Rua Ricardo Jorge dá os mesmos valores que na medição da zona (mediana 5,06 m, percentil 10 de 4,89 m).

## Caso a caso

As 14 ruas abaixo de 5,80 m foram verificadas uma a uma (`verify.py` → `verify.json`):

* **Dois sentidos.** Em todas, pelo menos uma carreira passa nos dois sentidos pela mesma linha do horário
  (`routes`: para cada carreira, o número de pontos medidos em cada sentido e o afastamento mediano ao eixo, em
  metros). Os dois sentidos não vêm de ruas paralelas.
* **Estacionamento de cada lado** (`parking_left_pct`, `parking_right_pct`, `parking_one_side_pct`). Só a Rua
  Ricardo Jorge tem estacionamento dos dois lados. Em seis das outras há estacionamento de um lado só, em parte do
  percurso: Rua Aliança Operária (23%), Rua das Amoreiras (22%), Rua da Graça (20%), Calçada do Grilo (16%),
  Praça das Flores (5%) e Rua Nova da Piedade (2%). Nas restantes sete não há.

`panels.py` desenha 80 m de cada rua à mesma escala (figura 5 do estudo técnico), a meio do troço contínuo
mais longo abaixo de 5,80 m, com os passeios e os edifícios da mesma cartografia (camada 53, pedidos à CML para
cada janela). `panels.json` tem, para cada rua, a largura livre medida a meio desse troço e o comprimento do
troço. Na Rua Ricardo Jorge, essa largura é de 4,90 m, a mesma da medição detalhada do caso.

Os dois scripts leem `city_stations.csv`, que `scan.py` produz e que não está no repositório (14 MB).

## Cautelas

* Cartografia de 2016–2020 e horário de 27 de outubro de 2026.
* Mede-se todo o percurso, cruzamentos incluídos; nas avenidas com separador pode medir-se só uma faixa.
* As ruas com o mesmo nome em sítios diferentes da cidade juntam-se numa só linha.
* «Dois sentidos» segundo o horário: nos bairros antigos, percursos em anel ou ruas paralelas a menos de 10 m
  podem contar como dois sentidos.
* 40 dos 17 001 polígonos da cartografia tinham geometria inválida e foram corrigidos (`buffer(0)`) antes de
  medir.
* A comparação é de medianas: há ruas com pontos abaixo da linha cuja mediana fica acima.

## Reproduzir

```bash
uv run python -I cases/lisboa-rua-ricardo-jorge/city_scan/fetch.py <raw>
uv run python -I cases/lisboa-rua-ricardo-jorge/city_scan/scan.py <raw> <out>
```

Os ficheiros de entrada não estão no repositório. Os usados, obtidos a 6 de dezembro de 2026:

| Ficheiro | Origem | sha256 |
|---|---|---|
| `axes.json` (4 919 eixos) | CML MapaBase, camada 79, 18:00 UTC | `4062a06658c02c24cf4966e092df2cd8352543a5871af6b7664df2a68ce97f93` |
| `cartography.json` (17 001 polígonos) | CML MapaBase, camada 53, 18:02 UTC | `1e63d7e7a25da1cd488d96c1cefc767c2fe5381b498907bc81cc89e45e8a422e` |
| `carris_gtfs.zip` | Mobility Database, mdb-2929-202610200105 (o feed fixado pelo caso) | `c7550ea2d2f039d127d9d3dbbcb28687b2d1f958f36999d79fe30c2f76d1c1d7` |

A cartografia e os eixos são servidos ao vivo pela CML: se forem atualizados, o resultado pode mudar.
A medição demora cerca de 12 minutos.
