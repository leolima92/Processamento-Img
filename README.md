# Processamento de Imagens

Repositório de aulas, exemplos e exercícios da disciplina de **Processamento de Imagens**.

## Conteúdo

### Aula 1

- Conversão de imagens usando `Pillow`.
- Leitura da extensão do arquivo com `pathlib`.
- Visualização da imagem convertida.

### Aula 2

- Criação de interfaces gráficas com `PySimpleGUI`.
- Entrada e exibição de textos.
- Abertura de imagens pelo computador.
- Download de uma imagem a partir de uma URL.
- Conversão da imagem baixada para PNG.

## Estrutura do projeto

```text
.
├── Aula1/
│   └── aula1.py
├── Aula2/
│   ├── aula2.py
│   ├── continuacao.py
│   └── exercicio1.py
├── img/
├── requirements.txt
└── README.md
```

## Requisitos

- Python 3
- Dependências listadas em `requirements.txt`

Instale as dependências com:

```bash
pip install -r requirements.txt
```

## Como executar

Na raiz do repositório, execute um dos exemplos:

```bash
python Aula1/aula1.py
python Aula2/aula2.py
python Aula2/continuacao.py
python Aula2/exercicio1.py
```

O exemplo da Aula 1 espera encontrar um arquivo chamado `image.jpeg` na pasta de execução e salva o resultado como `image.png`.

Os programas da Aula 2 abrem uma janela gráfica. No `exercicio1.py`, é possível selecionar uma imagem local ou informar uma URL para baixá-la e convertê-la.

## Observações

- Execute os exemplos em um ambiente com suporte a janelas gráficas.
- Os arquivos gerados pelos exemplos podem ser salvos na raiz do projeto, dependendo do caminho informado.
