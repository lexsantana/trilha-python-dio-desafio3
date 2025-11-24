# 📝 Comentários sobre a solução implementada — Desafio 3

## Resumo
Implementei um decorador `log_transacao` que registra chamadas importantes em `log.txt` no mesmo diretório do script. O log inclui timestamp timezone-aware, nome da função, argumentos e valor retornado.

## Decisões técnicas
- Usei `pathlib.Path(__file__).resolve().parent` para localizar o diretório do script e garantir que `log.txt` seja sempre escrito em `Desafio 3/`.
- Usei `datetime.now(timezone.utc).astimezone()` para criar timestamps timezone-aware e compatíveis com várias versões do Python.
- Usei `repr()` para gravar argumentos/retornos de forma segura.
- O decorador é resiliente: caso ocorra erro ao gravar o log, o programa apenas imprime uma mensagem de erro sem interromper a execução.

## Observações
- Substituí imports depreciados `abstractproperty` e `abstractclassmethod` por `@property` + `@abstractmethod` e `@abstractmethod` conforme o caso.
- `log.txt` não é versionado (colocado no `.gitignore`) para evitar vazamento de dados sensíveis.

## Melhorias futuras
- Migrar para `logging` com handlers para console e arquivo, com rotação (RotatingFileHandler).
- Gravacao em JSON para facilitar ingestão em sistemas de análise.
- Criptografar ou sanitizar logs que contenham dados pessoais.
- Adicionar testes unitários que validem o conteúdo do `log.txt` (usar tmpdir/fixtures do pytest).