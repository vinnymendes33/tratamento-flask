# ==============================
# SISTEMA DE TRATAMENTO INDUSTRIAL
# ==============================

def converter_numero(valor):
    return float(valor.replace(".", "").replace(",", "."))


def formatar_br(valor):
    return f"{valor:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ==============================
# FORTENZA VIP
# ==============================
def fortenza_vip():
    print("\n=== FORTENZA VIP ===")

    quantidade = converter_numero(input("Digite a quantidade tratada (kg): "))
    vazao_fortenza = converter_numero(input("Digite a vazão do Fortenza: "))

    padrao = 0.900 * quantidade
    fortenza = vazao_fortenza * quantidade

    print("\n--- RESULTADOS ---")
    print("Padrão (0,900 fixo):", formatar_br(padrao))
    print("Fortenza:", formatar_br(fortenza))


# ==============================
# FORTENZA VIP TURBO
# ==============================
def fortenza_vip_turbo():
    print("\n=== FORTENZA VIP TURBO ===")

    quantidade = converter_numero(input("Digite a quantidade tratada (kg): "))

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


# ==============================
# MENU
# ==============================
def menu():
    while True:
        print("\n=== SISTEMA DE TRATAMENTO INDUSTRIAL ===")
        print("1 - Fortenza VIP")
        print("2 - Fortenza VIP Turbo")
        print("0 - Sair")

        opcao = input("\nDigite a opção: ")

        if opcao == "1":
            fortenza_vip()
        elif opcao == "2":
            fortenza_vip_turbo()
        elif opcao == "0":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida!")


menu()
