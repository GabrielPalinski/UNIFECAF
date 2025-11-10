import csv

def gerar_orcamento():

    print("      GERADOR DE ORÇAMENTO DE ALUGUEL  ")

    # Mostrando os tipos de imóveis disponíveis
    print("\nEscolha o tipo de imóvel:")
    print("1 - Apartamento")
    print("2 - Casa")
    print("3 - Estúdio")

    tipo = int(input("Digite o número do tipo de imóvel: "))

    # Variáveis base
    valor_aluguel = 0
    valor_contrato = 2000
    tipo_imovel = ""

    
    # APARTAMENTO
    
    if tipo == 1:
        tipo_imovel = "Apartamento"
        valor_aluguel = 700
        quartos = int(input("Quantos quartos (1 ou 2)? "))

        if quartos == 2:
            valor_aluguel += 200

        garagem = input("Deseja vaga de garagem? (s/n): ")
        if garagem.lower() == "s":
            valor_aluguel += 300

        criancas = input("Possui crianças? (s/n): ").lower()
        # ✅ Desconto obrigatório conforme a regra
        if criancas == "n":
            desconto = valor_aluguel * 0.05
            valor_aluguel -= desconto
            print(f"Desconto aplicado de 5%: -R$ {desconto:.2f}")
    

    # CASA

    elif tipo == 2:
        tipo_imovel = "Casa"
        valor_aluguel = 900
        quartos = int(input("Quantos quartos (1 ou 2)? "))

        if quartos == 2:
            valor_aluguel += 250

        garagem = input("Deseja vaga de garagem? (s/n): ")
        if garagem.lower() == "s":
            valor_aluguel += 300


    # ESTÚDIO
    elif tipo == 3:
        tipo_imovel = "Estúdio"
        valor_aluguel = 1200

        vagas = int(input("Quantas vagas de estacionamento? ")) 
        
        if vagas == 0:
            valor_aluguel += 0
        elif vagas == 2:
            valor_aluguel += 250
        elif vagas > 2:
            valor_aluguel += 250 + ((vagas - 2) * 60)

    else:
        print("Opção inválida! Tente novamente.")
        return

    # Parcelamento do contrato
    parcelas = int(input("Deseja parcelar o contrato em quantas vezes (1 a 5)? "))
    valor_parcela = valor_contrato / parcelas

    # Mostrando o resumo
    print("\n               ORÇAMENTO FINAL")
    print("Tipo de imóvel:", tipo_imovel)
    print(f"Valor do aluguel mensal: R$ {valor_aluguel:.2f}")
    print(f"Valor total do contrato: R$ {valor_contrato:.2f}")
    print(f"Parcelado em {parcelas}x de R$ {valor_parcela:.2f}")
   
    # Gerando o arquivo CSV com as 12 parcelas
    with open("orcamento_12_meses.csv", "w", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["Mês", "Aluguel (R$)", "Parcela Contrato (R$)", "Total Mensal (R$)"])

        for mes in range(1, 13):
            total_mes = valor_aluguel + valor_parcela
            escritor.writerow([mes, f"{valor_aluguel:.2f}", f"{valor_parcela:.2f}", f"{total_mes:.2f}"])

    print("\nArquivo 'orcamento_12_meses.csv' gerado com sucesso!✓")


# Função principal com loop
def main():
    while True:
        gerar_orcamento()

        # Pergunta se o usuário quer fazer outro orçamento
        repetir = input("Deseja gerar outro orçamento? (s/n): ").lower()
        if repetir != "s":
            print("\nEncerrando o programa!")
            break


# Executa o programa
if __name__ == "__main__":
    main()
