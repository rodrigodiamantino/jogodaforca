import random

print(' _______________________')
print('|***********************|')
print('|**** JOGO DA FORCA ****|')
print('|     Tema: Animais     |')    
print('|_______________________|\n')    

animais = ['ZEBRA', 'ORNITORRINCO', 'TAMANDUA', 'ELEFANTE', 'TARTARUGA', 'CHIMPANZE', 'HIPOPOTAMO', 'CARANGUEJO']
palavra = random.choice(animais)
palavra_oculta = ['_' for letra in palavra]
letras_usadas = []

tentativas = 0
max_tentativas = 6

print(' '.join(palavra_oculta), '\n')

while tentativas < max_tentativas:
    letra = input('Digite uma letra: ').upper()

    if letra in letras_usadas:
        print('Você já digitou essa letra.\n')
        continue
    
    letras_usadas.append(letra)

    if letra in palavra:
        for i, l in enumerate(palavra):
            if l == letra:
                palavra_oculta[i] = letra
    else:
        print(f'A letra {letra} NÃO está na palavra.')
        tentativas += 1
        print(f'Chances restantes: {max_tentativas - tentativas}\n')
        if tentativas == max_tentativas:
            break

    print(' '.join(palavra_oculta))

    if '_' not in palavra_oculta:
        print(f'\nParabéns! Você adivinhou a palavra: {palavra}')
        break

    resposta = input('\nAdivinhar a palavra? (S/N): ').upper()
    if resposta == 'S':
        chute = input('Digite a palavra: ').upper()
        if chute == palavra:
            print('Você acertou a palavra!')
            break
        else:
            print(f'Você errou. A palavra era {palavra}.')
            break

if tentativas == max_tentativas:
    print(f'Acabou suas tentativas! A palavra era: {palavra}')
