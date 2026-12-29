import os
import json
import pandas as pd
from src.analise import (
    receita_total,
    total_pedidos,
    ticket_medio,
    clientes_unicos,
    taxa_cancelamento,
    receita_por_mes,
    receita_media_por_cliente,
    top_cidades,
)
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
MODEL = os.getenv("OPENROUTER_MODEL", "openrouter/free")

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "receita_total",
            "description": "Calcula a receita total (soma dos pedidos concluídos) em reais.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "total_pedidos",
            "description": "Quantidade de pedidos únicos concluídos.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "ticket_medio",
            "description": "Calcula o valor médio que cada compra gera para o estabelecimento (receita total divido pelos pedidos) em reais.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "clientes_unicos",
            "description": "Quantidade de clientes únicos com pedidos concluídos.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "taxa_cancelamento",
            "description": "Calcula os pedidos cancelados (soma dos pedidos cancelados) em porcentagem.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "receita_media_por_cliente",
            "description": "Calcula a receita media por clientes (receita total dividida pelos clientes) em reais.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "receita_por_mes",
            "description": "Calcula a receita total por mes em reais.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "top_cidades",
            "description": "Calcula as 5 cidades que mais geram receita em reais.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
]

TOOL_MAP = {
    "receita_total": receita_total,
    "total_pedidos": total_pedidos,
    "ticket_medio": ticket_medio,
    "clientes_unicos": clientes_unicos,
    "taxa_cancelamento": taxa_cancelamento,
    "receita_media_por_cliente": receita_media_por_cliente,
    "receita_por_mes": receita_por_mes,
    "top_cidades": top_cidades,
}

def ask_openrouter(question, df):
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return "Defina OPENROUTER_API_KEY no arquivo .env para conversar com os dados."

    messages = [
        {
            "role": "system",
            "content": (
                "Você é o assistente do DataPilot. Responda em português "
                "usando exclusivamente os números retornados pelas ferramentas. "
                "Nunca invente valores."
                "Formate valores monetários no padrão brasileiro com duas casas decimais "
                "(ex.: R$ 1.234,56)."
            ),
        },
        {"role": "user", "content": question},
    ]

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
        )
        msg = response.choices[0].message

        if not msg.tool_calls:
            return msg.content or "O modelo não encontrou uma resposta válida. Tente novamente."

        messages.append(msg)

        for tool_call in msg.tool_calls:
            name = tool_call.function.name
            func = TOOL_MAP.get(name)
            if not func:
                resultado = {"erro": f"Ferramenta '{name}' não encontrada."}
            else:
                resultado = func(df)
                if isinstance(resultado, pd.DataFrame):
                    resultado = resultado.to_dict(orient="records")

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(resultado, ensure_ascii=False, default=str),
            })

        final_response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
        )
        return final_response.choices[0].message.content or "Não foi possível gerar a resposta."

    except Exception as exc:
        print(f"[Erro OpenRouter]: {exc}")
        return "Não foi possível conectar ao OpenRouter. Tente novamente."