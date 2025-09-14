# ---------------------------------------------------------
# 🌊 MODELO DE IA PARA ANÁLISE DA QUALIDADE DA ÁGUA - GEOEARTH
# Autor: Eng. Malone Manuel | GeoEarth Lda.
# Descrição: Treinamento de um modelo IA para classificar a água
#            como Potável, Irrigação ou Imprópria com base em dados ambientais.
# ---------------------------------------------------------

# 📦 Importar bibliotecas essenciais
import pandas as pd  # Manipulação de dados com DataFrame
import numpy as np   # Operações matemáticas (opcional para análises estatísticas)

# 📊 Scikit-learn: ferramentas de machine learning
from sklearn.model_selection import train_test_split       # Divisão dos dados
from sklearn.preprocessing import LabelEncoder             # Codificação de classes (rótulos)
from sklearn.ensemble import RandomForestClassifier        # Modelo de classificação
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix  # Avaliação

# 💾 Salvar e carregar o modelo treinado
import joblib
import importlib

# Lista de bibliotecas a verificar
bibliotecas = ['pandas', 'numpy', 'sklearn', 'joblib']

print("🔍 Verificando bibliotecas instaladas:\n")
for lib in bibliotecas:
    encontrado = importlib.util.find_spec(lib)
    status = "✅ INSTALADA" if encontrado else "❌ NÃO INSTALADA"
    print(f"- {lib}: {status}")
import importlib

# Lista de bibliotecas a verificar
bibliotecas = ['pandas', 'numpy', 'sklearn', 'joblib']

print("🔍 Verificando bibliotecas instaladas:\n")
for lib in bibliotecas:
    encontrado = importlib.util.find_spec(lib)
    status = "✅ INSTALADA" if encontrado else "❌ NÃO INSTALADA"
    print(f"- {lib}: {status}")
# 📥 Carregar os dados simulados da qualidade da água
df = pd.read_csv("qualidade_agua_simulado_profissional_completo.csv")

# 👁️ Visualizar as primeiras linhas do dataset
print("\n📄 Primeiras linhas do dataset:")
print(df.head())

# 🧪 Separar os dados em variáveis preditoras (X) e variável alvo (y)
X = df.drop("Classificacao", axis=1)  # Todas as colunas, exceto a de saída
y = df["Classificacao"]               # Somente a coluna de saída

# 🔤 Codificar os rótulos (classificações: Potável, Imprópria, Irrigação)
le = LabelEncoder()
y_encoded = le.fit_transform(y)

print("\n📌 Classes encontradas:", list(le.classes_))

# ✂️ Dividir o conjunto de dados em treino (70%) e teste (30%)
X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.3, random_state=42)

print(f"\n📊 Total de amostras para treino: {len(X_train)}")
print(f"📊 Total de amostras para teste: {len(X_test)}")

# 🧠 Treinar o modelo de IA
modelo = RandomForestClassifier(n_estimators=100, random_state=42)
modelo.fit(X_train, y_train)

print("\n✅ Modelo treinado com sucesso!")

# 🧾 Fazer previsões e avaliar
y_pred = modelo.predict(X_test)

print(f"\n🎯 Acurácia do modelo: {accuracy_score(y_test, y_pred):.2f}")
print("\n📌 Matriz de confusão:")
print(confusion_matrix(y_test, y_pred))

print("\n📄 Relatório de classificação:")
print(classification_report(y_test, y_pred, target_names=le.classes_))

# 💾 Salvar o modelo e o codificador de rótulos
joblib.dump(modelo, "modelo_agua_geoearth.joblib")
joblib.dump(le, "codificador_rotulos.joblib")

print("\n💾 Modelo e codificador salvos com sucesso!")
