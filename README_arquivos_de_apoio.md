# Integração dos Módulos 1 e 2 — Carangos S/A

## Organização das pastas

Mantenha todos estes arquivos e pastas no mesmo diretório principal:

- `main.py`
- `config.py`
- `utils.py`
- `relatorio_modelo.py`
- `modulo_1_operacional/`
- `modulo_2_estoque/`

Não coloque `config.py`, `utils.py` ou `relatorio_modelo.py` dentro das pastas dos módulos. Os dois módulos importam esses arquivos pelo nome, então eles precisam ficar na raiz, ao lado de `main.py`.

## Para que serve cada arquivo de apoio?

- `config.py`: concentra capacidades, dias de operação, metas de eficiência e limite de reposição.
- `utils.py`: reúne funções para validar opções, números, textos e datas.
- `relatorio_modelo.py`: cria o cabeçalho e grava relatórios em TXT ou JSON.
- `main.py`: integra os módulos e compartilha os dados da produção com o estoque.

## Como executar

Abra o terminal na pasta principal do projeto e execute:

```bash
python main.py
```

Para o Módulo 2 usar a produção real, execute primeiro o Módulo 1 e, ao sair dele, escolha o Módulo 2 no menu principal. Também existe a opção 3 para executar os dois em sequência.

## Atenção

Os arquivos de apoio foram escritos para atender aos nomes de funções e constantes que aparecem nos dois códigos enviados. Confira os valores de capacidade e os critérios de eficiência com o enunciado original da atividade antes de entregar. Preencha nomes, turma e data nos cabeçalhos.
