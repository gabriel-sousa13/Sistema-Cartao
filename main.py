cartoes = [
    {
        "nome": "Connect" ,
        "renda_minima": 0,
        "cashback": 0.01,
        "milhas": 0,
        "anuidade": 0
    },   
    {
        "nome": "Gold",
        "renda_minima": 1500,
        "cashback": 0,
        "milhas": 0,
        "anuidade": 440
    },
    { 
        "nome": "Platinum",
        "renda_minima": 2000,
        "cashback": 0,
        "milhas": 1.0,
        "anuidade": 588
    },
    { 
        "nome": "Black",
        "renda_minima": 3000,
        "cashback": 0.5,
        "milhas": 0,
        "anuidade": 1068
    },
    { 
        "nome": "Infinite",
        "renda_minima": 6000,
        "cashback": 0,
        "milhas": 1.7,
        "anuidade": 1400
    },
    { 
        "nome": "Dux",
        "renda_minima": 20000,
        "cashback": 2.0,
        "milhas": 3.0,
        "anuidade": 1680
    },
    {
        "nome": "Flamengo BRB",
        "renda_minima": 700,
        "cashback": 0,
        "milhas": 0.9,
        "anuidade": 440
    }     
              
]

def filtro_renda(cartoes,renda):
    cartoes_adequados = [] 
    for cartao in cartoes:
        if renda >= cartao["renda_minima"]:
            cartoes_adequados.append(cartao)
    return cartoes_adequados

renda = float(input("Qual a sua renda mensal: "))
preferencia_cliente = str(input("Voce prefere milhas ou cashback: ")) 

cartoes_adequados_primeira_fase =  filtro_renda(cartoes,renda)

def filtro_beneficio(cartoes_adequados_primeira_fase, preferencia_cliente):
    
    cartoes_adequados_segunda_fase = []
    preferencia_cliente = preferencia_cliente.lower().strip()
    if preferencia_cliente[0] == "c":
        for cartao in cartoes_adequados_primeira_fase:
            if cartao["cashback"] > 0:
                cartoes_adequados_segunda_fase.append(cartao)
            
    elif preferencia_cliente[0] == "m":
        for cartao in cartoes_adequados_primeira_fase:
            if cartao["milhas"] > 0:
                cartoes_adequados_segunda_fase.append(cartao)
                
    return cartoes_adequados_segunda_fase

cartoes_adequados_segunda_fase = filtro_beneficio(cartoes_adequados_primeira_fase, preferencia_cliente)
variavel_anuidade = str(input("Deseja um cartrao sem anuidade? "))

def anuidade(cartoes_adequados_segunda_fase,variavel_anuidade):
    cartoes_adequados_terceira_fase = []
    varialvel_anuidade = variavel_anuidade.lower().strip()
    if varialvel_anuidade[0] == "s":
        for cartao in cartoes_adequados_segunda_fase:
            if cartao["anuidade"] <= 0:
                cartoes_adequados_terceira_fase.append(cartao)
                
    if varialvel_anuidade[0] == "n":
        for cartao in cartoes_adequados_segunda_fase:
            if cartao["anuidade"] > 0:
                cartoes_adequados_terceira_fase.append(cartao)
        
    return cartoes_adequados_terceira_fase

print(anuidade(cartoes_adequados_segunda_fase,variavel_anuidade))