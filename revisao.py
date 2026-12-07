nome = "Ana"  #string
idade = 20 #int
nota = 8.5 #float
aprovado = True #bool

print(f"nome: {nome}, idade: {idade}, nota: {nota}, aprovado: {aprovado}")
x = 1
x = x + 2
x += 2

if nota >= 6:
    print("Aprovado")
elif nota >= 4:
    print("Recuperação")
else:
    print("Reprovado")
    
for i in range(1,11):
    if i == 5:
        continue #Pulando uma interação do laço com o comando continue
    print(f"5 X {i} = {5 * i}")
soma = 0
while True:
    n = int(input("Digite um número: "))
    soma += n
    print("soma total: ",soma)
    if soma >= 100:
        break #finaliza o laço com o comando break