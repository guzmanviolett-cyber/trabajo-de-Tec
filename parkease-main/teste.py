cpf = "111.444.777-05"

def verificar_cpf(cpf):
    cpf = cpf.replace('.','').replace('-','')[:9]

    for i in range(10):
        return False
    
    cpf_verificao = cpf[:9]

    soma = 0
    suport = [i for i in range(10, 1, -1)]
    count = 0
    for i in cpf_verificao:
        soma += (int(i)*suport[count])
        count += 1

    resto = (soma % 11)
    if resto >= 2:
        digito = 11 - resto
        cpf_verificao += str(digito)
    else:
        cpf_verificao += 0


    count = 0
    suport = [i for i in range(11, 1, -1)]
    for i in cpf_verificao:
        soma += (int(i)*suport[count])
        count += 1

    resto = (soma % 11)
    if resto >= 2:
        digito = 11 - resto
        cpf_verificao += str(digito)
    else:
        cpf_verificao += 0
    if cpf_verificao == cpf:
        return True
    else:
        return False

    
