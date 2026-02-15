def formatar_br(valor):
    return f"{valor:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")

def calcular(quantidade, vazao):
    return round(quantidade * vazao, 1)
