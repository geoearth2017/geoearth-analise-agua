# ---------------------------------------------------------
# 🌊 GEOEARTH LAB - Análise Inteligente da Qualidade da Água com IA
# Autor: Eng. Malone Manuel | GeoEarth Lda.
# Descrição: Interface interativa com Streamlit para classificar amostras
#            de água como Potável, Irrigação ou Imprópria com base em IA,
#            incluindo visualizações gráficas e relatórios automáticos.
# ---------------------------------------------------------

import streamlit as st
import pandas as pd
import joblib
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.metrics import classification_report, confusion_matrix
from io import BytesIO
from fpdf import FPDF
import tempfile
import os

st.set_page_config(page_title="GeoEarth Análise Água IA", layout="wide")

st.title("🔬 GeoEarth LAB - Análise Inteligente da Qualidade da Água com IA")

st.markdown("""
Bem-vindo à plataforma de análise da qualidade da água! 💧  
Carregue um ficheiro **CSV** com os seguintes parâmetros para prever a classificação da amostra de água e explorar os dados graficamente:

- pH  
- Nitratos (mg/L)  
- Fosfatos (mg/L)  
- Coliformes (UFC/100mL)  
- E. coli (UFC/100mL)  
- Turbidez (NTU)  
- Condutividade (µS/cm)  
- Chumbo (Pb) (mg/L)  
- Ferro (Fe) (mg/L)  
- Sódio (Na) (mg/L)  
- Oxigénio dissolvido (mg/L)  
- DBO (mg/L)  
""")

# Criar diretórios se não existirem
os.makedirs("reports", exist_ok=True)
os.makedirs("exports", exist_ok=True)

data = None
uploaded_file = st.file_uploader("Carregue o ficheiro CSV com os parâmetros:", type="csv")

if uploaded_file:
    try:
        data = pd.read_csv(uploaded_file)
        parametros_esperados = [
            "pH", "Nitratos (mg/L)", "Fosfatos (mg/L)", "Coliformes (UFC/100mL)",
            "E. coli (UFC/100mL)", "Turbidez (NTU)", "Condutividade (µS/cm)",
            "Chumbo (Pb) (mg/L)", "Ferro (Fe) (mg/L)", "Sódio (Na) (mg/L)",
            "Oxigénio dissolvido (mg/L)", "DBO (mg/L)"
        ]
        faltando = [c for c in parametros_esperados if c not in data.columns]
        if faltando:
            st.error(f"⚠️ Parâmetros ausentes: {', '.join(faltando)}")
            st.stop()

        st.subheader("📄 Dados carregados:")
        st.write(data)

        if "Classificacao" in data.columns:
            data = data.drop(columns=["Classificacao"])

        modelo = joblib.load("modelo_agua_geoearth.joblib")
        le = joblib.load("codificador_rotulos.joblib")

        pred = modelo.predict(data)
        data["Classificacao Prevista"] = le.inverse_transform(pred)

        st.success("✅ Classificação realizada com sucesso!")
        st.subheader("📊 Resultado da Previsão:")
        st.write(data)

        csv_result = data.to_csv(index=False).encode('utf-8')
        st.download_button("📥 Baixar CSV com Classificação Prevista", data=csv_result, file_name="exports/resultado_classificacao_agua.csv")

        buffer_excel = BytesIO()
        with pd.ExcelWriter(buffer_excel, engine="xlsxwriter") as writer:
            data.to_excel(writer, sheet_name="Previsao", index=False)
        buffer_excel.seek(0)
        st.download_button("📊 Baixar Excel com Classificação Prevista", data=buffer_excel, file_name="exports/classificacao_agua.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

        def gerar_pdf(df, figs):
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=12)
            pdf.cell(200, 10, "Relatório de Qualidade da Água", ln=True, align='C')
            pdf.ln(10)
            colunas = df.columns
            for i in range(min(10, len(df))):
                linha = df.iloc[i]
                for col in colunas:
                    texto = f"{col}: {linha[col]}"
                    pdf.cell(200, 10, texto[:95], ln=True)
                pdf.ln(5)
            for fig in figs:
                with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
                    fig.savefig(tmp.name)
                    pdf.image(tmp.name, w=180)
                    pdf.ln(5)
            caminho_pdf = os.path.join("reports", "relatorio_agua.pdf")
            pdf.output(caminho_pdf)
            return caminho_pdf

        figuras_para_pdf = []
        fig_corr, ax_corr = plt.subplots(figsize=(10, 8))
        sns.heatmap(data[parametros_esperados].corr(), annot=True, cmap="coolwarm", ax=ax_corr)
        ax_corr.set_title("Mapa de Correlação")
        figuras_para_pdf.append(fig_corr)

        caminho_pdf = gerar_pdf(data, figuras_para_pdf)
        with open(caminho_pdf, "rb") as f:
            st.download_button("📄 Baixar PDF com Relatório e Gráficos", data=f.read(), file_name="relatorio_agua.pdf", mime="application/pdf")

        st.subheader("📋 Distribuição das Classificações Previstas")
        fig_count, ax = plt.subplots()
        sns.countplot(x="Classificacao Prevista", data=data, order=le.classes_, palette="Set2", ax=ax)
        st.pyplot(fig_count)

        st.subheader("📦 Boxplots Comparativos")
        for param in ["pH", "Turbidez (NTU)", "DBO (mg/L)", "Chumbo (Pb) (mg/L)", "Nitratos (mg/L)"]:
            fig_box, ax_box = plt.subplots()
            sns.boxplot(x="Classificacao Prevista", y=param, data=data, palette="Set3", ax=ax_box)
            ax_box.set_title(f"{param} por Classificação")
            st.pyplot(fig_box)

        st.subheader("🔎 Scatter Plot entre dois Parâmetros")
        eixo_x = st.selectbox("Eixo X", parametros_esperados)
        eixo_y = st.selectbox("Eixo Y", parametros_esperados, index=1)
        fig_scat, ax_scat = plt.subplots()
        sns.scatterplot(x=data[eixo_x], y=data[eixo_y], hue=data["Classificacao Prevista"], ax=ax_scat)
        st.pyplot(fig_scat)

        st.subheader("📈 Correlação entre Parâmetros")
        fig_corr2, ax_corr2 = plt.subplots(figsize=(10, 8))
        sns.heatmap(data[parametros_esperados].corr(), annot=True, cmap="coolwarm", ax=ax_corr2)
        st.pyplot(fig_corr2)

        st.subheader("🧾 Relatório Automático (Auto-avaliação)")
        cm = confusion_matrix(pred, pred)
        report = pd.DataFrame(classification_report(pred, pred, target_names=le.classes_, output_dict=True)).transpose()

        fig_cm, ax_cm = plt.subplots()
        sns.heatmap(cm, annot=True, cmap="Blues", xticklabels=le.classes_, yticklabels=le.classes_, ax=ax_cm)
        st.pyplot(fig_cm)
        st.dataframe(report)

    except FileNotFoundError as fnf:
        st.error(f"❌ Arquivo não encontrado: {fnf}")
    except Exception as e:
        st.error("❌ Erro ao processar os dados:")
        st.exception(e)
else:
    st.info("⏳ Aguardando o upload do ficheiro CSV com os parâmetros de água.")
