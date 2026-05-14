def definir_preco_ingresso(idade):
    if idade < 4:
        return 0
    
    elif 4 <= idade <= 18:
        return 20
    
    elif 12 <= idade < 59:
        return 40

    else:
        return 20