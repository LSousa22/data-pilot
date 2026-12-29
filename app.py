from src.agente import ask_openrouter
from src.analise import (
    load_data,
    receita_total,
    total_pedidos,
    ticket_medio,
    receita_por_mes,
    receita_media_por_cliente,
    top_cidades,
)

import streamlit as st
import plotly.express as px

df = load_data()

def main():
    st.set_page_config(
        page_title="DataPilot",
        page_icon=":material/analytics:",
        layout="wide",
    )

    with st.sidebar:
        pagina = st.radio("Menu", ["Painel", "Chat com os dados"])
        if pagina == "Painel":
            st.subheader(":material/tune: Controle")
            st.caption("Filtre a visualização")
            categories = st.pills(
                "Categorias",
                sorted(df["categoria"].unique()),
                selection_mode="multi",
                width="stretch",
                key="categories",
            )

    if pagina == "Chat com os dados":
        data_chat()
        return

    filtered_df = df[df["categoria"].isin(categories)] if categories else df

    data = receita_por_mes(filtered_df)

    with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
            with st.container(gap="xxsmall"):
                st.title(":material/space_dashboard: :violet[DataPilot]", anchor=False)
                st.caption("Visão consolidada das vendas por categoria e período.")
            st.badge("Painel de vendas", icon=":material/space_dashboard:", color="violet")

    st.space("small")

    revenue_panel, secondary_panel = st.columns([1.65, 1])

    with revenue_panel:
        st.metric(
            ":violet-badge[:material/paid: Receita total]",
            f"R$ {receita_total(filtered_df):,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
            border=True,
            height=315,
            chart_data=data["receita"].tolist(),
            chart_type="area",
            delta_color="violet",
        )

    with secondary_panel:
        st.metric(
            ":blue-badge[:material/receipt_long: Pedidos]",
            total_pedidos(filtered_df),
            border=True,
            height=95,
        )

        st.metric(
            ":green-badge[:material/payments: Ticket médio]",
            f"R$ {ticket_medio(filtered_df):,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
            border=True,
            height=95,
        )

        st.metric(
            ":yellow-badge[:material/paid: Receita média por cliente]",
            f"R$ {receita_media_por_cliente(filtered_df):,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
            border=True,
            height=95,
        )

    st.space("small")

    fig_mes = px.line(data, x="mes", y="receita", markers=True)
    fig_mes.update_traces(
        line={"color": "#cba6f7", "width": 3},
        marker={"color": "#b4befe", "size": 7},
        fill="tozeroy",
        fillcolor="rgba(203, 166, 247, 0.08)",
    )
    fig_mes.update_layout(
        height=380,
        margin={"l": 20, "r": 20, "t": 20, "b": 16},
        hovermode="x unified",
        xaxis_title=None,
        yaxis_title=None,
    )
    fig_mes.update_yaxes(tickprefix="R$ ", tickformat="~s")

    with st.container(border=True):
        with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
            st.subheader(":material/show_chart: Receita por mês")
            st.badge("Mensal", color="blue")
        st.plotly_chart(
            fig_mes,
            width="stretch",
            config={"displayModeBar": False, "scrollZoom": False},
        )
    fig_cidade = px.bar(top_cidades(filtered_df), x="cidade", y="receita")
    st.plotly_chart(
            fig_cidade,
            width="stretch",
            config={"displayModeBar": False, "scrollZoom": False},
    )

def data_chat():
    st.markdown(
        """
        <style>
        [data-testid="stChatMessage"] p { font-size: 1.15rem; line-height: 1.7; }
        [data-testid="stChatInput"] textarea { font-size: 1.1rem; }
        </style>       
        """,
        unsafe_allow_html=True,
    )
    st.title(":material/forum: :violet[Converse com os dados]", anchor=False)
    st.caption("Pergunte sobre os indicadores calculados no painel.")

    messages = st.session_state.setdefault("data_chat_messages", [])
    for message in messages:
        with st.chat_message(message["role"], avatar=message.get("avatar")):
            st.write(message["content"])

    if question := st.chat_input("Faça uma pergunta sobre dados", submit_mode="disable"):
        messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant", avatar=":material/robot_2:"):
            with st.spinner("Consultando os dados..."):
                answer = ask_openrouter(question, load_data())
            st.write(answer)
        messages.append({"role": "assistant", "content": answer, "avatar": ":material/robot_2:"})

if __name__ == "__main__":
    main()