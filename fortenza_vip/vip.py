def converter_numero(valor):
    return float(valor.replace(".", "").replace(",", "."))


def formatar_br(valor):
    return f"{valor:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")


def fortenza_vip():
    print("\n=== FORTENZA VIP ===")

    quantidade = input("Digite a quantidade tratada (kg): ")
    quantidade = converter_numero(quantidade)

    vazao_fortenza = input("Digite a vazão do Fortenza: ")
    vazao_fortenza = converter_numero(vazao_fortenza)

    padrao = 0.900 * quantidade
    fortenza = vazao_fortenza * quantidade

    print("\n--- RESULTADOS ---")
    print("Padrão (0,900 fixo):", formatar_br(padrao))
    print("Fortenza:", formatar_br(fortenza))
