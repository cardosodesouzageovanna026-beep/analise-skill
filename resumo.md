# Vendas da papelaria

O CSV original tem **182 linhas de dados e 8 colunas**, com registros de 01/01/2026 a 31/03/2026. Cada venda é identificada por `id_venda`. O arquivo original foi preservado. A cópia tem **180 linhas e 9 colunas**, uma por venda.

| Campo | Valores distintos no original | Vazios |
| --- | ---: | ---: |
| id_venda | 180 | 0 |
| data | 90 | 0 |
| cidade | 6 | 0 |
| categoria | 4 | 0 |
| produto | 6 | 0 |
| quantidade | 5 | 0 |
| preco_unitario | 6 | 0 |
| forma_pagamento | 3 preenchidos | 4 |

## Problemas e tratamento

- V0010 e V0020 tinham uma cópia exata cada. As duas cópias foram removidas antes da padronização, comparando as oito colunas originais. Cada ID ficou com um único registro.
- Seis registros tinham espaços nas extremidades do nome da cidade. Após a remoção, ficaram três cidades.
- Três registros usavam a grafia `acessórios`. As categorias foram padronizadas para Livros, Papelaria e Acessórios.
- Quatro pagamentos estavam vazios (2,2% das linhas originais) e receberam `Não informado`.
- As quantidades variaram de 1 a 5 e os preços unitários de R$ 3,50 a R$ 95,00. A coluna `valor_venda` foi calculada multiplicando `quantidade` por `preco_unitario`.

## Resultados

As 180 vendas somaram **R$ 20.059,00**, com 548 unidades vendidas. O valor vendido representa o total registrado nas vendas. A apuração de lucro exigiria dados de custos e despesas.

| Categoria | Valor vendido |
| --- | ---: |
| Acessórios | R$ 10.517,00 |
| Livros | R$ 7.438,00 |
| Papelaria | R$ 2.104,00 |

O gráfico `categorias.png` mostra que Acessórios teve o maior valor vendido no período, seguido por Livros e Papelaria.

| Cidade | Valor vendido |
| --- | ---: |
| Campinas | R$ 8.578,00 |
| Santos | R$ 6.937,50 |
| Sorocaba | R$ 4.543,50 |

O gráfico `cidades.png` mostra que Campinas teve o maior valor vendido entre as três cidades, seguida por Santos e Sorocaba.
