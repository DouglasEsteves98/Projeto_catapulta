import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Configura o estilo visual padrão dos gráficos
sns.set_theme(style="whitegrid")

def plotar_real_vs_previsto(y_real, y_previsto):
    """
    Gera um gráfico de dispersão comparando os valores reais com os previstos.
    """
    fig, ax = plt.subplots(figsize=(8, 6))
    
    sns.scatterplot(x=y_real, y=y_previsto, ax=ax, color="steelblue", alpha=0.7)
    
    min_val = min(min(y_real), min(y_previsto))
    max_val = max(max(y_real), max(y_previsto))
    ax.plot([min_val, max_val], [min_val, max_val], color="red", linestyle="--", label="Ajuste Perfeito")
    
    ax.set_title("Qualidade do Ajuste: Valores Reais vs. Previstos", fontsize=14, fontweight="bold")
    ax.set_xlabel("Distância Real (cm)", fontsize=12)
    ax.set_ylabel("Distância Prevista pelo Modelo (cm)", fontsize=12)
    ax.legend()
    
    fig.tight_layout()
    return fig

def plotar_pareto_efeitos(nomes_efeitos, valores_coeficientes):
    """
    Gera um diagrama de Pareto ordenando a importância absoluta de cada efeito.
    """
    if nomes_efeitos[0] == 'intercepto':
        nomes_efeitos = nomes_efeitos[1:]
        valores_coeficientes = valores_coeficientes[1:]
        
    valores_absolutos = np.abs(valores_coeficientes)
    indices_ordenados = np.argsort(valores_absolutos)[::-1]
    nomes_ordenados = [nomes_efeitos[i] for i in indices_ordenados]
    valores_ordenados = [valores_absolutos[i] for i in indices_ordenados]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    sns.barplot(x=valores_ordenados, y=nomes_ordenados, ax=ax, palette="viridis")
    
    ax.set_title("Diagrama de Pareto: Importância dos Efeitos na Distância", fontsize=14, fontweight="bold")
    ax.set_xlabel("|Efeito| sobre a Distância (cm)", fontsize=12)
    ax.set_ylabel("Fatores e Interações", fontsize=12)
    
    fig.tight_layout()
    return fig