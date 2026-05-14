from precificacao import definicao_preco_ingresso

def test_insencao_crianca():
    assert definicao_preco_ingresso(3) == 0

def test_meia_entrada():
    assert definicao_preco_ingresso(4) == 20
    assert definicao_preco_ingresso(18) == 20

def test_inteira_adulto():
    assert definicao_preco_ingresso(19) == 40
    assert definicao_preco_ingresso(59) == 40

def test_meia_entrada_idoso():
    assert definicao_preco_ingresso(60) == 20
    assert definicao_preco_ingresso(80) == 20