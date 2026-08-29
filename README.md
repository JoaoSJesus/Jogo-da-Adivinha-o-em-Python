# Jogo da Adivinhação (em Python)

Um jogo simples em Python onde o computador escolhe um número secreto entre 1 e 100 e o jogador tenta adivinhar em até 100 tentativas.

## Descrição

O script principal é `main.py`. A cada tentativa, o jogador informa um número e o programa informa se o número secreto é maior ou menor que o chute, ou se o jogador acertou.

## Requisitos

- Python 3.6 ou superior

## Como executar

1. Clone o repositório ou baixe os arquivos.
2. Abra um terminal na pasta do projeto.
3. Execute:

```bash
python main.py
```

(Se seu sistema usa `python3` como comando, use `python3 main.py`.)

## Regras do jogo

- O número secreto é um inteiro entre 1 e 100 (inclusive).
- Você tem até 100 tentativas.
- Se digitar um número fora do intervalo (menor que 1 ou maior que 100), o jogo pede para tentar novamente e a tentativa não é contabilizada.

## Sobre o código

- Arquivo principal: `main.py`.
- O número secreto é gerado randomicamente com `random.randint(1, 100)`.
- O programa lê a entrada do usuário com `input()` e converte para inteiro.

## Melhorias sugeridas

- Tratar exceções quando o usuário digita algo que não é número (atualmente o programa lança um `ValueError`).
- Limitar a contagem de tentativas corretamente (atualmente o laço vai de 1 a 100 e conta mesmo quando a entrada é inválida; ajustar para não contar entradas inválidas se desejado).
- Adicionar testes automatizados.

## Contribuição

Sinta-se à vontade para abrir issues ou pull requests com correções, melhorias ou novos recursos.

## Licença

Adicione uma licença se desejar — por exemplo, MIT.

## Contato

Se quiser entrar em contato, abra uma issue no repositório.
