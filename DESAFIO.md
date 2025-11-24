# 📘 Descrição do Desafio: Manipulação de Arquivos

## Contexto
No sistema bancário, precisamos auditar as ações dos usuários gravando logs persistentes para análise posterior.

## Objetivo
Modificar o decorador de log para que ele grave, em `log.txt`, informações completas de cada chamada de função.

## Requisitos
- Registrar: data/hora (dia/mês/ano hora:minuto:segundo), nome da função, argumentos, valor retornado.
- Arquivo: `log.txt`.
- Se já existir, adicionar ao final (modo append).
- Cada entrada de log deve estar em uma única linha.

## Entregáveis
- Código Python com decorador que grava logs.
- `log.txt` gerado automaticamente (não comitado).
- Documentação (`README.md`, `COMENTARIOS_SOLUCAO.md`).
