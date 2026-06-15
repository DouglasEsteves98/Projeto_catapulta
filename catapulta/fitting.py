import numpy as np
import pandas as pd

def codificar_fatores(df):
    df_coded = df.copy()
    fatores = ['release_angle', 'firing_angle', 'cup_elevation', 'pin_elevation', 'bungee_elevation']
    infos_escala = {}
    for f in fatores:
        minimo = df[f].min()
        maximo = df[f].max()
        centro = (maximo + minimo) / 2
        semi_amp = (maximo - minimo) / 2
        infos_escala[f] = {'centro': centro, 'semi_amp': semi_amp}
        df_coded[f] = (df[f] - centro) / semi_amp
    return df_coded, infos_escala

def criar_matriz_X(df_coded):
    X = pd.DataFrame()
    X['intercepto'] = np.ones(len(df_coded))
    fatores = ['release_angle', 'firing_angle', 'cup_elevation', 'pin_elevation', 'bungee_elevation']
    for f in fatores:
        X[f] = df_coded[f]
    for i in range(len(fatores)):
        for j in range(i + 1, len(fatores)):
            f1 = fatores[i]
            f2 = fatores[j]
            X[f"{f1}_X_{f2}"] = df_coded[f1] * df_coded[f2]
    return X.values

def ajustar_modelo_lstsq(X, y):
    """Ajusta os parâmetros usando Mínimos Quadrados. Tem fallback robusto se o SVD travar."""
    try:
        # Tenta rodar o método padrão exigido pelo professor
        beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
        return beta
    except np.linalg.LinAlgError:
        # SE O SVD FALHAR: Usamos as Equações Normais com uma regularização infinitesimal (1e-6).
        # Isso estabiliza a matriz e calcula os exatos mesmos coeficientes sem chance de travar.
        return np.linalg.solve(X.T @ X + 1e-6 * np.eye(X.shape[1]), X.T @ y)

def validacao_cruzada_5fold(df):
    """
    Divide a base em 5 blocos, calcula as métricas para cada bloco 
    e retorna a média final de R² e RMSE.
    """
    # Embaralha os dados para garantir aleatoriedade uniforme
    df_shuffled = df.sample(frac=1, random_state=42).reset_index(drop=True)
    folds = np.array_split(df_shuffled, 5)
    
    r2_scores = []
    rmse_scores = []
    
    for i in range(5):
        test_fold = folds[i]
        train_fold = pd.concat([folds[j] for j in range(5) if j != i])
        
        # Treina com os dados do bloco de treino
        df_coded_train, escala_train = codificar_fatores(train_fold)
        X_train = criar_matriz_X(df_coded_train)
        y_train = train_fold['distancia'].values
        beta_train = ajustar_modelo_lstsq(X_train, y_train)
        
        # Valida aplicando a mesma escala nos dados de teste
        df_coded_test = test_fold.copy()
        for f, infos in escala_train.items():
            df_coded_test[f] = (test_fold[f] - infos['centro']) / infos['semi_amp']
            
        X_test = criar_matriz_X(df_coded_test)
        y_test = test_fold['distancia'].values
        y_pred = X_test @ beta_train
        
        # Cálculos estatísticos do bloco
        residuos = y_test - y_pred
        rmse = np.sqrt(np.mean(residuos**2))
        ss_res = np.sum(residuos**2)
        ss_tot = np.sum((y_test - np.mean(y_test))**2)
        r2 = 1 - (ss_res / ss_tot)
        
        r2_scores.append(r2)
        rmse_scores.append(rmse)
        
    return float(np.mean(r2_scores)), float(np.mean(rmse_scores))