from math import sqrt


def linha():
    print(15 * '-=')


def questao1(t:int):
    a = t + 8
    b = 12
    c = 15
    st = 2 * (a * b + a * c + b * c)
    print('Questão #1')
    print('Letra A')
    print(f'St = 2 * ({a}*{b} + {a}*{c} + {b}*{c})')
    print(f'St = 2 * ({a*b} + {a*c} + {b*c})')
    print(f'St = 2 * {a*b+a*c+b*c}')
    print(f'St = {st}')
    
    print('Letra B')
    v = a * b * c
    print(f'V = {a} * {b} * {c}')
    print(f'V = {v}')

    
def questao2(t:int):
    l = t + 6
    sb = l * l
    h = 18
    v = sb * h / 3.0
    print('Questão #2')
    print('Letra A')
    print(f'Sb = {l} * {l}')
    print(f'Sb = {sb}')
    print('Letra B')
    print(f'V = {sb} * {h} / 3')
    print(f'V = {v}')    


def questao3(t:int):
    r = t + 4
    h = 20
    sb = 3.14 * r * r
    sl = 2 * 3.14 * r * h
    st = 2 * sb + sl
    v = sb * h
    print('Questão #3')
    print('Letra A')
    print(f'Sb = Pi *{r}^2')
    print(f'Sb = {r*r} * Pi')
    print(f'Sb = {sb}')
    print(f'Sl = 2 * Pi * {r} * {h}')
    print(f'Sl = {sl}')
    print(f'St = 2 * {sb} + {sl}')
    print(f'St = {2*sb} + {sl}')
    print(f'St = {st}')
    
    print('Letra B')
    print(f'V = Pi * {r} * {r} * {h}')
    print(f'V = {r*r*h} * Pi')
    print(f'V ={v:.5f}')

    
def questao4(t:int):
    l = t + 12
    st = 6 * l * l
    v = l * l * l
    print('Questão #4')
    print('Letra A')
    print(f'St = 6 * {l} * {l}')
    print(f'St = 2 * {l*l}')
    print(f'St = {st}')
    print('Letra B')
    print(f'V = {l}^3')
    print(f'V = {v}')
   
    
def questao5(t:int):
    r = 10
    R = t + 10
    area = 3.14 * (R * R - r * r)
    print('Questão #5')
    print(f'S = Pi * ({R}^2 - {r}^2)')
    print(f'S = Pi * ({R*R} - {r*r})')
    print(f'S = Pi * {R**2 - r**2}')
    print(f'S = {area}')

        
def questao6(t:int):
    l = t + 8
    s = l * l * sqrt(3) / 4
    print('Questão #6')
    print(f'S = {l}^2 * Raiz_3 / 4')
    print(f'S = {s:.5f}')


def questao7(t:int):
    r = 12
    h = t + 9
    g = sqrt(r * r + h * h)
    sl = 3.14 * r * g
    print('Questão #7')
    print('Letra A')
    print(f'g = raiz({r} + {h})')
    print(f'g = raiz({r*r} + {h*h})')
    print(f'g = raiz({r**2 + h**2})')
    print(f'g = {g:.5f}')
    print('Letra B')
    print(f'Sl = {sl:5f}')


def questao9(t:int):
    l = t + 5
    h = 15
    sb = l * l * sqrt(3) / 4
    v = sb * h
    print('Questão 9')
    print('Letra A')
    print(f'Sb = {l}^2 * raiz(3) / 4')
    print(f'Sb = {l*l} * raiz(3) / 4') 
    print(f'Sb = {sb:.5f}')
    print('Letra B') 
    print(f'V = {sb:.5f} * {h}') 
    print(f'V = {v:.5f}') 

    
def questao10(t:int):
    l = t + 7
    soma = 6 * l
    st = l * l * sqrt(3)
    print('Questão 10')
    print('Letra A')
    print(f'S = 6 * {l}')
    print(f'S = {soma}')
    print('Letra B')
    print(f'St = {l}^2 * raiz(3)')
    print(f'St = {l*l} * raiz(3)')
    print(f'St = {st:.5f}')     


def resolverQuestoes(t:int):
    questao1(t)
    linha()
    questao2(t)
    linha()
    questao3(t)
    linha()
    questao4(t)
    linha()
    questao5(t)
    linha()
    questao6(t)
    linha()
    questao7(t)
    linha()
    questao9(t)
    linha()
    questao10(t)
    
    
resolverQuestoes(10)
