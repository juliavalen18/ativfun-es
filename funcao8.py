def analisar_lista (numeros): 
    soma_total = sum(numeros)
    maior_numero = max(numeros)
    return (soma_total, maior_numero)

minha_lista = {18,8,28,6,16,26}

resultado = analisar_lista(minha_lista)

soma, maior = resultado 

print (f"lista analisada: {minha_lista}")
print ("-" * 30)
print (f"soma de todos os numeros: {soma}")
print (f"o maior numero na lista é: {maior}")
print (f"\nResultado como tupla: {resultado}")
    
    