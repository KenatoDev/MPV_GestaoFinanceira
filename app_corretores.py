import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="BrokCash | Gestão Financeira para Corretores",
    page_icon="💚",
    layout="wide",
)

# Estilo visual BrokCash (Azul-Marinho + Verde Crescimento)
st.markdown(
    """
    <style>
        .brok-hero {
            background: linear-gradient(135deg, #0F172A 0%, #1E3A5F 70%, #0F9D58 100%);
            padding: 1.6rem 2rem;
            border-radius: 14px;
            color: #FFFFFF;
            margin-bottom: 0.9rem;
        }
        .brok-hero h1 {
            color: #FFFFFF !important;
            margin: 0;
            font-size: 2rem;
            letter-spacing: -0.5px;
        }
        .brok-badge {
            display: inline-block;
            background-color: rgba(16, 185, 129, 0.22);
            border: 1px solid #10B981;
            color: #A7F3D0;
            padding: 0.18rem 0.65rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            margin-bottom: 0.5rem;
        }
        .brok-slogan {
            color: #E2E8F0;
            font-size: 1.05rem;
            margin: 0.35rem 0 0 0;
        }
        .brok-meta {
            color: #CBD5E1;
            font-size: 0.85rem;
            margin: 0.6rem 0 0 0;
        }
        div[data-testid="stMetric"] {
            background-color: #FFFFFF;
            border: 1px solid #CBD5E1;
            border-left: 4px solid #0F9D58;
            padding: 0.8rem 1rem;
            border-radius: 10px;
        }
    </style>
    <div class="brok-hero">
        <span class="brok-badge">PROJETO DE EXTENSÃO INTERDISCIPLINAR • VERSÃO BETA</span>
        <h1>BrokCash</h1>
        <p class="brok-slogan">Transforme suas comissões em um negócio previsível.</p>
        <p class="brok-meta">
            Atividades Práticas Interdisciplinares de Extensão II • Gestão em Negócios Imobiliários •
            Desenvolvido por <strong>Paulo Kenato Gomes Francisco Carvalho</strong> (Matrícula: 01870493)
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander("ℹ️ Sobre o Projeto de Extensão Interdisciplinar"):
    st.markdown(
        "- **Natureza:** Projeto de Extensão Interdisciplinar — *Atividades Práticas Interdisciplinares de Extensão II*\n"
        "- **Instituição:** Grupo Ser Educacional | **Curso:** Gestão em Negócios Imobiliários\n"
        "- **Discente Responsável:** Paulo Kenato Gomes Francisco Carvalho (**Matrícula:** 01870493)\n"
        "- **Área Temática:** Empreendedorismo para um Futuro Financeiramente Sustentável\n"
        "- **Ação Aplicada:** Workshop *Educação Financeira para Corretores* — RE/MAX Vida Nova (Carpina – PE)\n"
        "- **Objetivo:** Apoiar corretores de imóveis na separação entre finanças pessoais (PF) e profissionais (PJ), "
        "no provisionamento de custos de campo e na formação de capital de giro frente à renda variável."
    )


def fmt_brl(valor: float) -> str:
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


if "comissao_valor" not in st.session_state:
    st.session_state.comissao_valor = 10000.0

st.markdown("### 1. Escolha um cenário ou digite sua comissão")
b1, b2, b3 = st.columns(3)
if b1.button("🚀 Primeiro CRECI (R$ 10.000)", use_container_width=True):
    st.session_state.comissao_valor = 10000.0
if b2.button("📈 Médio Padrão (R$ 25.000)", use_container_width=True):
    st.session_state.comissao_valor = 25000.0
if b3.button("🏆 Alto Padrão 1M+ (R$ 60.000)", use_container_width=True):
    st.session_state.comissao_valor = 60000.0

col_esq, col_dir = st.columns([1, 1.3])

with col_esq:
    st.markdown("### ⚙️ Parâmetros da Comissão")
    comissao = st.number_input(
        "Valor da comissão líquida recebida (R$)",
        min_value=500.0,
        max_value=500000.0,
        step=500.0,
        key="comissao_valor",
    )

    st.markdown("**Método das 4 Fatias (%)**")
    p_imp = st.slider("Impostos / MEI / Contabilidade (%)", 0, 30, 10)
    p_mkt = st.slider("Prospecção e Marketing (%)", 0, 40, 15)
    p_res = st.slider("Capital de Giro / Reserva (%)", 0, 50, 25)
    p_pro = st.slider("Pró-Labore (Conta Pessoal PF) (%)", 0, 80, 50)

    soma_perc = p_imp + p_mkt + p_res + p_pro
    if soma_perc != 100:
        st.error(f"⚠️ A soma das fatias está em **{soma_perc}%**. Ajuste para fechar em **100%**.")
    else:
        st.success("✅ Distribuição fechada em **100%**.")

    st.divider()
    st.markdown("### 🚗 Custo Mensal de Estar em Campo (PJ)")
    c_desloc = st.number_input("Deslocamento / Combustível (R$/mês)", 0.0, value=600.0, step=50.0)
    c_placas = st.number_input("Placas / Material gráfico (R$/mês)", 0.0, value=200.0, step=50.0)
    c_trafego = st.number_input("Impulsionamento / Redes sociais (R$/mês)", 0.0, value=400.0, step=50.0)
    c_fixos = st.number_input("Portais / CRECI / Telefonia (R$/mês)", 0.0, value=300.0, step=50.0)
    custo_campo_mes = c_desloc + c_placas + c_trafego + c_fixos

    custo_pessoal_mes = st.number_input("Custo de vida mensal (PF) (R$/mês)", 500.0, value=3500.0, step=100.0)

with col_dir:
    st.markdown("### 📊 Divisão Prática da Comissão")

    v_imp = comissao * (p_imp / 100)
    v_mkt = comissao * (p_mkt / 100)
    v_res = comissao * (p_res / 100)
    v_pro = comissao * (p_pro / 100)

    m1, m2 = st.columns(2)
    m1.metric(f"🏛️ Impostos ({p_imp}%)", fmt_brl(v_imp), "Conta PJ — Tributos")
    m2.metric(f"📣 Prospecção / Marketing ({p_mkt}%)", fmt_brl(v_mkt), "Conta PJ — Operação")

    m3, m4 = st.columns(2)
    m3.metric(f"🛡️ Capital de Giro ({p_res}%)", fmt_brl(v_res), "Conta PJ — Reserva")
    m4.metric(f"💼 Pró-Labore ({p_pro}%)", fmt_brl(v_pro), "Conta PF — Seu salário")

    df_div = pd.DataFrame({
        "Fatia": [
            "1. Impostos / MEI",
            "2. Prospecção & Marketing",
            "3. Capital de Giro (Reserva)",
            "4. Pró-Labore (PF)",
        ],
        "Percentual (%)": [p_imp, p_mkt, p_res, p_pro],
        "Valor (R$)": [round(v_imp, 2), round(v_mkt, 2), round(v_res, 2), round(v_pro, 2)],
        "Destino": ["Conta PJ", "Conta PJ", "Conta PJ (Liquidez)", "Conta Pessoal (PF)"],
    })

    st.dataframe(df_div, use_container_width=True, hide_index=True)
    st.bar_chart(df_div.set_index("Fatia")[["Valor (R$)"]], color="#0F9D58")

    st.divider()
    st.markdown("### ⏳ Termômetro de Fôlego Financeiro")
    meses_campo = (v_mkt + v_res) / custo_campo_mes if custo_campo_mes > 0 else 0.0
    meses_pf = v_pro / custo_pessoal_mes if custo_pessoal_mes > 0 else 0.0

    f1, f2 = st.columns(2)
    f1.metric(
        "Custo mensal da operação (PJ)",
        fmt_brl(custo_campo_mes),
        f"Fôlego em campo: {meses_campo:.1f} meses",
    )
    f2.metric(
        "Custo de vida mensal (PF)",
        fmt_brl(custo_pessoal_mes),
        f"Pró-labore cobre: {meses_pf:.1f} meses",
    )

    if meses_campo >= 3 and meses_pf >= 2:
        st.success(
            "🏆 **Caixa saudável:** esta comissão mantém sua prospecção ativa e protege suas contas pessoais "
            "enquanto você trabalha o próximo fechamento."
        )
    elif meses_campo >= 1.5:
        st.warning(
            "⚠️ **Atenção ao fôlego:** mantenha rigor na separação PF × PJ e priorize reforçar o Capital de Giro "
            "para atravessar meses sem vendas sem endividamento."
        )
    else:
        st.error(
            "🚨 **Alerta de caixa:** o custo mensal está alto em relação a esta comissão. "
            "Revise gastos fixos e direcione o máximo possível para reserva e prospecção de alto retorno."
        )

st.divider()
st.caption(
    "BrokCash • Projeto de Extensão Interdisciplinar (Atividades Práticas Interdisciplinares de Extensão II) | "
    "Gestão em Negócios Imobiliários — Paulo Kenato Gomes Francisco Carvalho (Matrícula: 01870493) | "
    "Grupo Ser Educacional"
)
