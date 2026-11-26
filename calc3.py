def validar_idade(idade):
    if idade<0:
        return "Idade Invalida"
    if idade>=18:
        return True
    else:
        return False