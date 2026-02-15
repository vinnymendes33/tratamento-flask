def converter_numero(valor):
    return float(valor.replace(".", "").replace(",", "."))


def formatar_br(valor):
    return f"{valor:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")


def fortenza_vip_turbo():
    print("\n=== FORTENZA VIP TURBO ===")

    quantidade = input("Digite a quantidade tratada (kg): ")
    quantidade = converter_numero(quantidade)

    print("\nDigite as 4 vazões:")

    calda = converter_numero(input("Calda Adicional: "))
    fortenza = converter_numero(input("Fortenza: "))
    cruiser = converter_numero(input("Cruiser: "))
    epivio = converter_numero(input("Epivio: "))

    resultado_calda = calda * quantidade
    resultado_fortenza = fortenza * quantidade
    resultado_cruiser = cruiser * quantidade
    resultado_epivio = epivio * quantidade

    print("\n--- RESULTADOS ---")
    print("Calda Adicional:", formatar_br(resultado_calda))
    print("Fortenza:", formatar_br(resultado_fortenza))
    print("Cruiser:", formatar_br(resultado_cruiser))
    print("Epivio:", formatar_br(resultado_epivio))
