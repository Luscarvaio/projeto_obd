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


print(classificar_distancia(-1))
print(classificar_distancia(0))
print(classificar_distancia(7))
print(classificar_distancia(7.1))
print(classificar_distancia(15))
print(classificar_distancia(30))
print(classificar_distancia(30.1))

