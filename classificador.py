def classificar_distancia(d):
    if d > 30:
        return "livre"
    elif d > 15:
        return "aviso"
    elif d > 7:
        return "alerta"
    elif d >= 0:
        return "frenagem"
    else:
        return "erro"


