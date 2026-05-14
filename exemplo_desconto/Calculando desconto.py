def calcula_desconto_pix(valor):
    desconto = valor * 2
    return desconto

valor = float(input("Digite o valor da compra: "))
desconto = calcula_desconto_pix(valor)
valor_final = valor - desconto


print (f"Desconto da compra: R$ {desconto:.2f}")
print (f"Valor a pagar com o desconto: R$ {valor_final:.2f}")