#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
exercicios_livro.py - Exercícios clássicos de livros de Python, resolvidos.

Cada exercício é uma função. No final do arquivo, um autoteste com
`assert` confere todas as respostas: se rodar sem erro, está tudo certo.

    python3 exercicios_livro.py

Exercícios:
  1 - Soma de 1 até n
  2 - Fatorial
  3 - Sequência de Fibonacci
  4 - Número primo
  5 - Palíndromo
  6 - Inverter texto
  7 - Contar vogais
  8 - Maior e menor de uma lista
"""


def soma_ate(n):
    """Soma todos os inteiros de 1 até n. Ex.: soma_ate(10) == 55."""
    return sum(range(1, n + 1))


def fatorial(n):
    """Fatorial de n. Ex.: fatorial(5) == 120."""
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


def fibonacci(quantidade):
    """Primeiros `quantidade` números de Fibonacci. Ex.: fibonacci(7) == [0, 1, 1, 2, 3, 5, 8]."""
    seq = []
    a, b = 0, 1
    for _ in range(quantidade):
        seq.append(a)
        a, b = b, a + b
    return seq


def eh_primo(n):
    """True se n é primo. Ex.: eh_primo(7) == True, eh_primo(8) == False."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def eh_palindromo(texto):
    """True se o texto lê igual de trás pra frente (ignora espaços e caixa)."""
    limpo = "".join(texto.lower().split())
    return limpo == limpo[::-1]


def inverter(texto):
    """Texto invertido. Ex.: inverter('python') == 'nohtyp'."""
    return texto[::-1]


def contar_vogais(texto):
    """Quantidade de vogais do texto. Ex.: contar_vogais('python') == 1."""
    return sum(1 for letra in texto.lower() if letra in "aeiou")


def maior_e_menor(numeros):
    """(maior, menor) de uma lista. Ex.: maior_e_menor([3, 1, 4]) == (4, 1)."""
    return max(numeros), min(numeros)


def autoteste():
    assert soma_ate(10) == 55
    assert soma_ate(100) == 5050
    assert fatorial(0) == 1
    assert fatorial(5) == 120
    assert fibonacci(7) == [0, 1, 1, 2, 3, 5, 8]
    assert eh_primo(7) is True
    assert eh_primo(8) is False
    assert eh_primo(2) is True
    assert eh_primo(1) is False
    assert eh_palindromo("ovo") is True
    assert eh_palindromo("Ame a ema") is True
    assert eh_palindromo("python") is False
    assert inverter("python") == "nohtyp"
    assert contar_vogais("python") == 1
    assert contar_vogais("programacao") == 5
    assert maior_e_menor([3, 1, 4, 1, 5, 9, 2, 6]) == (9, 1)
    print("Autoteste: TODOS os exercícios passaram! ✓")


if __name__ == "__main__":
    print("Exercícios de livro - respostas de exemplo:")
    print("soma_ate(100)      =", soma_ate(100))
    print("fatorial(6)        =", fatorial(6))
    print("fibonacci(10)      =", fibonacci(10))
    print("primos até 30      =", [n for n in range(2, 31) if eh_primo(n)])
    print("'Ame a ema' é palíndromo?", eh_palindromo("Ame a ema"))
    print()
    autoteste()
