# DataPilot

Aplicação de um painel interativo de vendas em Python com agente de IA conectado via OpenRouter. Primeiramente, ele organiza e prepara os dados, após isso usa de métricas variadas para gerar diferentes resultados e por meio do agente permite consultar os resultados que foram obtidos.

> O projeto utiliza uma base de dados de vendas fictícias destinada para fins de estudo e aprendizado.

## Estrutura do projeto

```text
data-pilot/
├── data/
│   ├── raw/sales.csv          # Dados originais
│   └── processed/sales_clean.csv  # Dados limpos
├── src/
│   ├── analise.py             # ETL e funções de métricas
│   └── agente.py              # OpenRouter e definição das ferramentas
├── app.py                     # Interface Streamlit (Painel + Chat)
├── .env.example               # Modelo das variáveis de ambiente
├── .gitignore
├── requirements.txt
└── README.md
```

## Como executar

1. Crie e ative o ambiente virtual:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Instale as dependências:
   ```powershell
   pip install -r requirements.txt
   ```
3. Configure as variáveis de ambiente:
   - Copie `.env.example` para `.env`.
   - Adicione sua chave gratuita do [OpenRouter](https://openrouter.ai/keys):
     ```text
     OPENROUTER_API_KEY=sua_chave_aqui
     OPENROUTER_MODEL=openrouter/free
     ```
4. Gere os dados limpos:
   ```powershell
   python src/analise.py
   ```
5. Execute a aplicação:
   ```powershell
   python -m streamlit run app.py --server.address 127.0.0.1
   ```

## Imagens do projeto

### Painel de Vendas

<img width="1388" height="581" alt="Painel de vendas part 1" src="https://github.com/user-attachments/assets/87530d8a-e329-4461-bc7e-39c2a1020ebb" />

<img width="1035" height="533" alt="Painel de vendas part 2" src="https://github.com/user-attachments/assets/0385397b-b4a4-4970-a9d7-49da0afd2cd8" />

<img width="1032" height="492" alt="Painel de vendas part 3" src="https://github.com/user-attachments/assets/0466ae65-def5-4e7a-8088-6d7d5b0c94af" />

### Chat com os dados

<img width="1388" height="734" alt="Chat com dados part 1" src="https://github.com/user-attachments/assets/223eed5d-24a7-4044-af42-3bd0918857f0" />

<img width="1055" height="447" alt="Chat com dados part 2" src="https://github.com/user-attachments/assets/877aff6b-c5f1-4c30-bc70-a6d825843203" />

## Ferramentas

O agente recebe as funções criadas (ferramentas) e quando uma pergunta é realizada solicita-se a execução de uma dessas funções para retornar o resultado esperado.

| Ferramenta | Retorno |
| --- | --- |
| `receita_total` | Total de receita gerada somando todos os pedidos concluídos. |
| `total_pedidos` | Quantidade de pedidos únicos concluídos. |
| `ticket_medio` | Valor médio que cada compra gera para o estabelecimento. |
| `clientes_unicos` | Quantidade de clientes únicos com pedidos concluídos. |
| `taxa_cancelamento` | Percentual de pedidos cancelados. |
| `receita_por_mes` | Receita total por mês em reais. |
| `receita_media_por_cliente` | Receita média por clientes em reais. |
| `top_cidades` | As 5 cidades que mais geram receita. |

As perguntas devem remeter os dados presentes nas ferramentas e gráficos para evitar erros.

## Melhorias

- Nova métrica **`receita_media_por_cliente`**, exibida no painel e disponível como ferramenta no chat.
- Novo gráfico de barras **`top_cidades`** no painel e ferramenta correspondente no chat.

## Observações

- Os modelos gratuitos possuem limites de tokens e disponibilidade indefinida dependendo da data de uso. O tempo de resposta também pode variar em relação a qualidade e o tempo.
- As conclusões retornadas pelo modelo devem ser verificadas com os dados utilizados.

## Tecnologias 

- [Python](https://docs.python.org/3/)
- [Pandas](https://pandas.pydata.org/docs/)
- [Plotly Express](https://plotly.com/python/plotly-express/)
- [Streamlit](https://docs.streamlit.io/)
- [python-dotoenv](https://pypi.org/project/python-dotenv/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [OpenRouter — Free Models Router](https://openrouter.ai/openrouter/free)
