import numpy as np
from scipy.optimize import minimize, differential_evolution

def otimizar_configuracao(catapulta_obj, metodo='L-BFGS-B'):
    """
    Encontra os melhores parâmetros físicos de forma ultra-otimizada
    usando álgebra matricial do NumPy.
    """
    limites = [
        (156, 176), # A: release_angle
        (90, 140),  # B: firing_angle
        (211, 290), # C: cup_elevation
        (100, 200), # D: pin_elevation
        (100, 200)  # E: bungee_elevation
    ]
    
    target = catapulta_obj.target
    beta = catapulta_obj.parametros
    escala = catapulta_obj._escala
    
    # Extrai centros e semi-amplitudes em arrays NumPy rápidos para evitar o Pandas no loop
    fatores = ['release_angle', 'firing_angle', 'cup_elevation', 'pin_elevation', 'bungee_elevation']
    centros = np.array([escala[f]['centro'] for f in fatores])
    semi_amps = np.array([escala[f]['semi_amp'] for f in fatores])
    
    def funcao_objetivo(x):
        # 1. Codifica os fatores em escala -1 a +1
        x_coded = (x - centros) / semi_amps
        
        # 2. Constrói a linha da matriz X (Intercepto + 5 fatores)
        linha_X = [1.0] + list(x_coded)
        
        # 3. Adiciona as interações de 2 fatores na mesma ordem exata do fitting.py
        for i in range(5):
            for j in range(i + 1, 5):
                linha_X.append(x_coded[i] * x_coded[j])
        
        # 4. Multiplicação matricial direta
        dist_prevista = np.dot(linha_X, beta)
        return abs(dist_prevista - target)

    if metodo == 'differential_evolution':
        resultado = differential_evolution(funcao_objetivo, bounds=limites, seed=42)
    else:
        chute_inicial = [166, 115, 250, 150, 150]
        resultado = minimize(funcao_objetivo, chute_inicial, bounds=limites, method='L-BFGS-B')
        
    return resultado.x, resultado.fun