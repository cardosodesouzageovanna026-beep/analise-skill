# Verificação das vendas da papelaria

A conferência executada com `.venv/Scripts/python.exe` leu `vendas_papelaria.csv`, `papelaria_limpa.csv`, `resumo.md` e `graficos.py`. O SHA-256 do original coincidiu com o obtido antes do tratamento.

- O original tinha 182 linhas de dados, 8 colunas e 180 IDs distintos. Os dois IDs repetidos, V0010 e V0020, tinham registros idênticos em todas as colunas. A cópia preservou todos os 180 IDs, cada um em uma única linha, e ficou com 9 colunas.
- A comparação por ID confirmou seis ajustes de espaços em cidade, três ajustes em categoria e quatro pagamentos preenchidos com `Não informado`. Os demais campos originais coincidiram linha a linha.
- O recálculo independente usou o módulo `csv` para leitura e `Decimal` para os valores monetários. Multiplicar quantidade por preço unitário no original, contando uma vez cada ID após verificar as duplicatas, resultou em 180 vendas e R$ 20.059,00. O mesmo cálculo na cópia produziu o mesmo total e conferiu com `valor_venda` em cada linha. As quantidades somaram 548 unidades.
- As categorias reconciliaram com o total geral. Acessórios (R$ 10.517,00), Livros (R$ 7.438,00) e Papelaria (R$ 2.104,00) somaram R$ 20.059,00. Campinas (R$ 8.578,00), Santos (R$ 6.937,50) e Sorocaba (R$ 4.543,50) também somaram R$ 20.059,00.
- A revisão de `graficos.py` confirmou que o código lê `papelaria_limpa.csv`, soma `valor_venda` por categoria e por cidade e usa uma escala comum com origem em zero. O script foi executado e os dois PNGs passaram pela verificação de integridade.
- Os totais e os rankings de `resumo.md` coincidiram com o recálculo. Acessórios e Campinas lideraram seus respectivos agrupamentos de valor vendido no período de 01/01/2026 a 31/03/2026. A apuração de lucro exigiria dados de custos e despesas.
