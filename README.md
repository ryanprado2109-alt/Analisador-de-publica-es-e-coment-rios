# 📊 Analisador de Publicações e Comentários

Projeto desenvolvido em Python utilizando a API pública [JSONPlaceholder](https://jsonplaceholder.typicode.com/) para consultar usuários, suas publicações e os respectivos comentários.

O programa permite analisar as publicações de um usuário, contabilizar comentários e identificar informações relevantes sobre seu conteúdo.

## 🚀 Funcionalidades

- Busca de usuários por ID.
- Consulta das publicações vinculadas ao usuário.
- Consulta dos comentários de cada publicação.
- Contagem de comentários por publicação.
- Identificação da publicação mais comentada.
- Identificação do título com maior quantidade de caracteres.
- Validação da entrada do usuário.
- Tratamento de erros HTTP, conexão e timeout.

## 🛠️ Tecnologias utilizadas

- **Python 3**
- **Requests:** para realizar requisições HTTP e consumir a API.
- **JSON:** para interpretar e manipular os dados recebidos.

## 📚 Conceitos aplicados

Durante o desenvolvimento, foram utilizados conceitos importantes de programação:

- Requisições HTTP utilizando GET.
- Consumo de APIs REST.
- Manipulação de JSON.
- Dicionários e listas.
- Estruturas de repetição (`while` e `for`).
- Estruturas condicionais (`if` e `else`).
- Tratamento de exceções (`try` e `except`).
- Parâmetros de consulta (`params`).
- Tratamento de erros HTTP com `raise_for_status()`.
- Manipulação de dados com `len()`, `max()` e `lambda`.

## ⚙️ Como executar

**1. Clone o repositório:**

```bash
git clone https://github.com/ryanprado2109-alt/Analisador-de-publica-es-e-coment-rios.git
```

**2. Entre na pasta do projeto:**

```bash
cd Analisador-de-publica-es-e-coment-rios
```

**3. Instale a dependência:**

```bash
pip install requests
```

**4. Execute o programa:**

```bash
python main.py
```

**5. Informe o ID do usuário** quando solicitado.

## 🌐 API utilizada

O projeto utiliza a API pública JSONPlaceholder:

https://jsonplaceholder.typicode.com/

Endpoints utilizados:

- `/users/{id}` — consulta os dados do usuário.
- `/posts?userId={id}` — consulta as publicações do usuário.
- `/comments?postId={id}` — consulta os comentários de cada publicação.

## 🎯 Objetivo do projeto

Este projeto foi desenvolvido com o objetivo de praticar Python e aprofundar conhecimentos sobre consumo de APIs, requisições HTTP, manipulação de dados e tratamento de exceções.

Também representa uma etapa do meu desenvolvimento na área de programação e automação.

---

**Desenvolvido por Rihan Prado**
