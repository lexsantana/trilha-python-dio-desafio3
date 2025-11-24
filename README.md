# 🧾 Desafio 3 — Manipulação de Arquivos com Python  
## Sistema Bancário com Log Persistente (log.txt)

Este repositório contém a solução do Desafio 3 da trilha Python, com foco em **manipulação de arquivos** e auditoria de operações bancárias.

### Objetivo
Transformar o decorador de log para que grave registros persistentes em `log.txt`, contendo:
- Data e hora (com segundos)
- Nome da função
- Argumentos recebidos
- Valor retornado
- Cada entrada em uma nova linha; modo append

### Arquivos principais
- `desafio_v1.py` — implementação completa do sistema (menu interativo).  
- `log.txt` — arquivo gerado automaticamente com os logs (não comitado por padrão).  
- `teste_rapido.py` — script de teste rápido (gera operações sem interação).  
- `DESAFIO.md` — enunciado do desafio.  
- `COMENTARIOS_SOLUCAO.md` — observações e melhorias.

### Como executar
1. Abra o terminal no diretório do projeto:
```bash
cd "/c/Users/Desktop/trilha-python-dio/Desafio 3"
```
2. Rode o programa:
```bash
python desafio_v1.py
```
3. Para testar automaticamente (script de exemplo):
```bash
python teste_rapido.py
```
4. Veja os logs:
```bash
# Git Bash / Linux / WSL
tail -n 50 "./log.txt"

# PowerShell
Get-Content .\log.txt -Tail 50
```

### Notas
- O arquivo log.txt é criado no mesmo diretório do script (Desafio 3) independentemente do diretório de trabalho (usa __file__).
- Recomendado não commitar log.txt (colocar no .gitignore) — logs podem conter dados sensíveis.

## Sobre o autor
**Alexsander Santana** — desenvolvedor com foco em Python, automação e qualidade de software.
Projeto feito para portfólio / demonstração de capacidades com decoradores, arquivos, OOP e testes simples