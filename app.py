from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Data(BaseModel):
    dia: int
    mes: int
    ano: int

def reduce22(n):
    while n > 22:
        n = sum(map(int, str(n)))
    return n

def soma_ano(ano):
    return sum(map(int, str(ano)))

@app.post("/matriz")
def calcular_matriz(data: Data):
    A = reduce22(data.dia)
    B = reduce22(data.mes)
    C = reduce22(soma_ano(data.ano))
    D = reduce22(A+B+C)
    E = reduce22(A+B+C+D)
    F, G, H, I = reduce22(A+B), reduce22(B+C), reduce22(C+D), reduce22(D+A)

    # círculos internos
    A1, B1, C1, D1 = reduce22(E+A), reduce22(E+B), reduce22(E+C), reduce22(E+D)
    E1, E2 = reduce22(F+G+H+I), reduce22(E+reduce22(F+G+H+I))

    # intermediários
    A2, B2, C2, D2 = reduce22(A+A1), reduce22(B+B1), reduce22(C+C1), reduce22(D+D1)
    F1, G1, H1, I1 = reduce22(E1+F), reduce22(E1+G), reduce22(E1+H), reduce22(E1+I)
    F2, G2, H2, I2 = reduce22(F+F1), reduce22(G+G1), reduce22(H+H1), reduce22(I+I1)

    # linha do bem-estar
    J, K, L = reduce22(C1+D1), reduce22(D1+reduce22(C1+D1)), reduce22(C1+reduce22(C1+D1))

    # coração
    M, N = reduce22(E+A1), reduce22(E+B1)

    # chakras
    chakras = {
        "coroa": {"fisico": A, "energia": B, "emocao": reduce22(A+B)},
        "terceiro_olho": {"fisico": A2, "energia": B2, "emocao": reduce22(A2+B2)},
        "garganta": {"fisico": A1, "energia": B1, "emocao": reduce22(A1+B1)},
        "coracao": {"fisico": M, "energia": N, "emocao": reduce22(M+N)},
        "plexo_solar": {"fisico": E, "energia": E, "emocao": reduce22(E+E)},
        "sacral": {"fisico": C1, "energia": D1, "emocao": reduce22(C1+D1)},
        "raiz": {"fisico": C, "energia": D, "emocao": reduce22(C+D)}
    }

    # propósitos
    ceu, terra = reduce22(B+D), reduce22(A+C)
    pessoal = reduce22(ceu+terra)
    homem, mulher = reduce22(F+H), reduce22(G+I)
    social = reduce22(homem+mulher)
    espiritual = reduce22(social+pessoal)
    planetario = reduce22(espiritual+social)

    propositos = {
        "ceu": ceu, "terra": terra, "pessoal": pessoal,
        "homem": homem, "mulher": mulher,
        "social": social, "espiritual": espiritual, "planetario": planetario
    }

    tarefas = {
        "ate_10": F, "ate_20": B, "ate_30": G,
        "ate_40": C, "ate_50": H, "ate_60": D, "ate_70": I
    }

    return {
        "entrada": data.dict(),
        "matriz": {"A": A, "B": B, "C": C, "D": D, "E": E, "E1": E1, "E2": E2,
                   "F": F, "G": G, "H": H, "I": I,
                   "A1": A1, "B1": B1, "C1": C1, "D1": D1,
                   "A2": A2, "B2": B2, "C2": C2, "D2": D2,
                   "F1": F1, "G1": G1, "H1": H1, "I1": I1,
                   "F2": F2, "G2": G2, "H2": H2, "I2": I2,
                   "J": J, "K": K, "L": L, "M": M, "N": N},
        "chakras": chakras,
        "propositos": propositos,
        "tarefas_da_alma": tarefas
    }
