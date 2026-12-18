# Controle de Validade de Medicamentos com Python e pandas

Projeto de portfólio de **Natalia Medeiro**, atendente de drogaria desde 2024 e estudante de Medicina Veterinária (Unijorge, turno noturno), com interesse em controle de qualidade e segurança de alimentos.

> ⚠️ **Dados fictícios:** o estoque usado aqui é simulado, criado só para treino e demonstração. Não são dados reais de nenhuma empresa.

## Por que este projeto?

Na minha rotina em drogaria, faço conferência de validade e lote, recebimento de mercadorias, controle de estoque, registro de temperatura e conferência de documentos de medicamentos controlados. Medicamento vencido não pode ser vendido: precisa ser segregado e descartado conforme procedimento, e o prejuízo fica para a loja.

Este projeto transforma essa vivência em análise de dados: em vez de conferir lote a lote na prateleira, o script lê o estoque inteiro e mostra **o que vence primeiro, onde está o risco e quanto dinheiro está parado em produto prestes a vencer** — seguindo a lógica PVPS/FEFO (primeiro que vence, primeiro que sai). A mesma lógica se aplica ao controle de validade em serviços e indústrias de alimentos, área em que quero atuar.

## O que o script faz

1. Lê o estoque (`dados_ficticios_estoque.csv`): medicamento, categoria, setor, lote, data de validade, quantidade e custo unitário.
2. Calcula os **dias para vencer** de cada lote a partir de uma data de referência.
3. Classifica cada lote em faixas de risco pensadas para medicamentos — a ação precisa começar meses antes do vencimento:
   - **Vencido** — segregar e descartar conforme procedimento
   - **Crítico (0–30 dias)** — ação imediata
   - **Atenção (31–90 dias)** — janela para troca/devolução ao fornecedor ou remanejamento
   - **Observar (91–180 dias)**
   - **OK (>180 dias)**
4. Resume lotes, unidades e **valor em estoque** por faixa de risco.
5. Mostra as categorias com mais lotes críticos e os **10 lotes mais urgentes**.
6. Exporta `alertas_validade.csv` com os lotes vencidos ou vencendo em até 90 dias, ordenados por urgência — a lista que a equipe usaria para agir.
7. Gera o gráfico `valor_em_risco_por_categoria.png`.

## Resultado (dados fictícios, referência 17/12/2026)

De 100 lotes analisados, **28 estavam vencidos ou vencendo em até 90 dias**, somando **R$ 22.516,10 em risco**. Antibióticos concentram o maior valor em risco (R$ 4.972,90), seguidos de antidiabéticos (R$ 3.885,00) e vitaminas (R$ 3.790,50) — ou seja, a ação prioritária seria negociar troca/devolução dessas categorias antes do vencimento.

![Valor em risco por categoria](valor_em_risco_por_categoria.png)

## Como rodar

```bash
pip install -r requirements.txt
python analise_validade.py
```

## Ferramentas

- Python
- pandas
- matplotlib

## Próximos passos

- [x] Gráfico de barras do valor em risco por categoria
- [ ] Dashboard em Power BI importando o mesmo CSV
- [ ] Alerta automático semanal dos lotes críticos
- [ ] Aplicar a mesma lógica a dados de controle de temperatura

## Sobre mim

Estudante de Medicina Veterinária com curso de Análise de Dados (SENAC). Uso Python (pandas), SQL, Excel e Word, e estou construindo meu caminho para atuar no controle de qualidade de alimentos de origem animal.
