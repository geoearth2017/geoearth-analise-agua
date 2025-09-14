# 🌊 GeoEarth LAB - Análise Inteligente da Qualidade da Água com IA

Uma plataforma interativa desenvolvida em **Python + Streamlit** que permite classificar amostras de água como **Potável**, **para Irrigação**, ou **Imprópria**, com base em um modelo de inteligência artificial. Inclui funcionalidades de visualizações gráficas e relatórios automáticos em **CSV**, **Excel** e **PDF**.

nano README.md
---

## 📦 Requisitos

* Python >= 3.8
* Pip ou Conda

### Instalar dependências:

```bash
pip install -r requirements.txt
```

Ou via Conda:

```bash
conda create -n geoearth python=3.10
conda activate geoearth
pip install -r requirements.txt
```

---

## 🚀 Executar a Aplicacão

```bash
streamlit run geoearth_lab_analise_agua_ia.py
```

---

## 📁 Estrutura do Projeto

```
.
├── geoearth_lab_analise_agua_ia.py      # Script principal da aplicação
├── modelo_agua_geoearth.joblib          # Modelo IA treinado
├── codificador_rotulos.joblib           # Codificador de rótulos
├── requirements.txt                     # Lista de dependências
├── reports/                             # Relatórios PDF gerados
├── exports/                             # Arquivos CSV e Excel exportados
```

---

## 📊 Funcionalidades

* Upload de CSV com 12 parâmetros fisico-químicos da água
* Classificação via IA com modelo treinado
* Visualizações gráficas:

  * Countplot
  * Boxplots comparativos
  * Scatter plot interativo
  * Mapa de correlação
* Exportação dos resultados:

  * CSV
  * Excel
  * PDF (com tabelas + gráficos)

---

## 👨🏽‍💻 Autor

**Eng. Malone Manuel**
GeoEarth Lda.

---

## 📄 Licença

Este projeto é de uso privado e protegido por direitos de autor (GeoEarth Lda. 2025).

