print('Escolha seu produto')
print('1 - Maça')
print('2 - banana')
print('3 - laranja')

total_maça = 0
total_banana = 0
total_laranja = 0
qnt_maça = 0
qnt_banana = 0
qnt_laranja = 0
while True:
    produto = int(input('Escolha um produto. 0 para sair: '))
    if produto == 0:
        break
    quantidade = int(input('Escolha a quantidade de produto: '))
    if produto == 1:
        qnt_maça += quantidade
        total_maça += quantidade * 1.6
    elif produto == 2:
        qnt_banana += quantidade
        total_banana += quantidade * 1.2
    elif produto == 3:
        qnt_laranja += quantidade
        total_laranja += quantidade * 1.4
total_geral = total_banana + total_laranja + total_maça

if total_maça > 0:
  print(f'\nQuantidade de maça: {qnt_maça}\nTotal a pagar: {total_maça} ')
if total_banana > 0:
  print(f'\nQuantidade de banana: {qnt_banana} \nTotal a pagar: {total_banana} ')
if total_laranja > 0:
  print(f'\nQuantidade de laranja: {qnt_laranja} \nTotal a pagar: {total_laranja} ')
print(f'\nTotal da compra: {total_geral}: ')

