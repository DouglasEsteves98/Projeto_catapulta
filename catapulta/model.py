import numpy as np
import pandas as pd
from catapulta.data_loader import carregar_dados_catapulta
from catapulta.fitting import codificar_fatores, criar_matriz_X, ajustar_modelo_lstsq, validacao_cruzada_5fold
from catapulta.optimization import otimizar_configuracao
from catapulta.visualization import plotar_real_vs_previsto, plotar_pareto_efeitos

class Catapulta:
    """Classe principal que encapsula a análise, ajuste e otimização da Catapulta."""
    
    def __init__(self, csv_path: str, target: float):
        self.csv_path = csv_path
        self.target = target
        self._parametros = None 
        self._escala = None
        self.dados = self.carregar_dados()

    @property
    def parametros(self) -> np.ndarray:
        return self._parametros

    def carregar_dados(self) -> pd.DataFrame:
        return carregar_dados_catapulta(self.csv_path)

    def analise_exploratoria(self) -> dict:
        return {
            "media_distancia": self.dados['distancia'].mean(),
            "distancia_maxima": self.dados['distancia'].max(),
            "distancia_minima": self.dados['distancia'].min()
        }

    def ajustar_modelo(self) -> None:
        df_coded, self._escala = codificar_fatores(self.dados)
        X = criar_matriz_X(df_coded)
        y = self.dados['distancia'].values
        self._parametros = ajustar_modelo_lstsq(X, y)

    def prever(self, df_entrada: pd.DataFrame) -> np.ndarray:
        df_coded = df_entrada.copy()
        for f, infos in self._escala.items():
            df_coded[f] = (df_entrada[f] - infos['centro']) / infos['semi_amp']
        X = criar_matriz_X(df_coded)
        return X @ self.parametros

    def avaliar_ajuste(self) -> dict:
        y_real = self.dados['distancia'].values
        y_previsto = self.prever(self.dados)
        residuos = y_real - y_previsto
        
        rmse = np.sqrt(np.mean(residuos**2))
        ss_res = np.sum(residuos**2)
        ss_tot = np.sum((y_real - np.mean(y_real))**2)
        r2 = 1 - (ss_res / ss_tot)
        
        return {"R2": r2, "RMSE": rmse}

    def executar_validacao_cruzada(self) -> dict:
        """Executa a validação cruzada exigida na Etapa 4 do projeto."""
        r2_cv, rmse_cv = validacao_cruzada_5fold(self.dados)
        return {"R2_CV_Medio": r2_cv, "RMSE_CV_Medio": rmse_cv}

    def otimizar(self, metodo: str = 'L-BFGS-B') -> dict:
        melhores_valores, menor_erro = otimizar_configuracao(self, metodo)
        nomes = ['release_angle', 'firing_angle', 'cup_elevation', 'pin_elevation', 'bungee_elevation']
        config_ideal = {nome: round(val, 2) for nome, val in zip(nomes, melhores_valores)}
        
        return {
            "config_ideal": config_ideal,
            "distancia_prevista_cm": round(self.target + menor_erro, 2),
            "erro_do_alvo_cm": round(menor_erro, 2)
        }

    def grafico_ajuste(self):
        y_real = self.dados['distancia'].values
        y_previsto = self.prever(self.dados)
        fig = plotar_real_vs_previsto(y_real, y_previsto)
        return fig

    def grafico_pareto(self):
        if self._parametros is None:
            print("Erro: Ajuste o modelo primeiro!")
            return None
        nomes_efeitos = ['intercepto', 'release_angle', 'firing_angle', 'cup_elevation', 'pin_elevation', 'bungee_elevation']
        fatores = ['release_angle', 'firing_angle', 'cup_elevation', 'pin_elevation', 'bungee_elevation']
        for i in range(len(fatores)):
            for j in range(i + 1, len(fatores)):
                nomes_efeitos.append(f"{fatores[i]}_X_{fatores[j]}")
        fig = plotar_pareto_efeitos(nomes_efeitos, self.parametros)
        return fig

    def __repr__(self) -> str:
        return f"Catapulta(Alvo={self.target} cm, Ensaios={len(self.dados)})"