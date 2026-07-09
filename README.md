<p align="center">
  <img src="assets/images/banner.png" alt="Financial Entry Automation">
</p>

<h1 align="center">Financial Entry Automation</h1>

<p align="center">
Automação de lançamentos financeiros em um sistema web utilizando <strong>Python</strong>, <strong>Playwright</strong> e <strong>OpenPyXL</strong>.
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-Automação-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)
![OpenPyXL](https://img.shields.io/badge/OpenPyXL-Excel-217346?style=for-the-badge)
![Git](https://img.shields.io/badge/Git-Versionamento-F05032?style=for-the-badge&logo=git&logoColor=white)

</p>

---

# 📌 Sobre o projeto

O **Financial Entry Automation** automatiza o cadastro de lançamentos financeiros em um sistema web.

Os dados são carregados automaticamente de uma planilha Excel, convertidos em objetos da aplicação e cadastrados utilizando **Playwright**, eliminando tarefas repetitivas e reduzindo erros de digitação.

Mais do que automatizar um processo, este projeto foi desenvolvido para praticar conceitos importantes de desenvolvimento de software, como:

- Modularização
- Organização em camadas
- Orientação a Objetos
- Logging
- Tratamento de exceções
- Código limpo

---

# 🎥 Demonstração

<p align="center">
<img src="assets/gifs/automacao.gif" width="900">
</p>

---

# 📸 Imagens do projeto

## Login

<p align="center">
<img src="assets/images/login.png" width="900">
</p>

---

## Tela de Lançamentos

<p align="center">
<img src="assets/images/lancamentos.png" width="900">
</p>

---

## Estrutura do Projeto

<p align="center">
<img src="assets/images/estrutura-projeto.png" width="600">
</p>

---

# 🚀 Funcionalidades

- ✅ Login automático
- ✅ Leitura de planilha Excel
- ✅ Conversão para objetos (`dataclass`)
- ✅ Cadastro automático de lançamentos
- ✅ Registro de logs
- ✅ Tratamento de exceções
- ✅ Código modular

---

# 🛠 Tecnologias utilizadas

- Python 3
- Playwright
- OpenPyXL
- Dataclasses
- Logging
- Git
- GitHub

---

# 📂 Estrutura do projeto

```text
financial-entry-automation
│
├── assets/
│   ├── gifs/
│   │   └── automacao.gif
│   │
│   └── images/
│       ├── banner.png
│       ├── estrutura.png
│       ├── lancamentos.png
│       └── login.png
│
├── data/
│   └── lancamentos.xlsx
│
├── logs/
│
├── src/
│   ├── auth.py
│   ├── config.py
│   ├── excel.py
│   ├── lancamentos.py
│   ├── logger.py
│   └── models.py
│
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

---

# 🔄 Fluxo da aplicação

```text
Planilha Excel
       │
       ▼
carregar_lancamentos()
       │
       ▼
Lista de objetos Lancamento
       │
       ▼
main.py
       │
       ├── fazer_login()
       ├── carregar_lancamentos()
       └── cadastrar_lancamento()
                     │
                     ▼
             Sistema Web
```

---

# 🧠 Conceitos aplicados

Durante o desenvolvimento deste projeto foram praticados conceitos importantes da engenharia de software.

- Organização de projetos em módulos
- Separação de responsabilidades
- Reutilização de código
- Dataclass
- Logging
- Tratamento de exceções
- Código limpo (Clean Code)

---

# ▶️ Como executar

### Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/financial-entry-automation.git
```

### Entre na pasta

```bash
cd financial-entry-automation
```

### Instale as dependências

```bash
pip install -r requirements.txt
```

### Instale os navegadores do Playwright

```bash
playwright install
```

### Execute o projeto

```bash
python main.py
```

---

# 📖 O que aprendi

Este foi um dos projetos que mais contribuiu para minha evolução em Python.

Além da automação web utilizando Playwright, tive a oportunidade de praticar conceitos fundamentais utilizados em projetos reais, como organização de código, modularização, modelagem de dados com `dataclass`, logging, tratamento de exceções e separação de responsabilidades.

Ao longo do desenvolvimento, refatorei diversas partes da aplicação para deixá-la mais legível, reutilizável e fácil de manter.

---

# 👨‍💻 Autor

**João Kennedy Gama**

Desenvolvedor Python em formação, com foco em automação de processos, análise de dados e desenvolvimento de software.

- LinkedIn: *(https://www.linkedin.com/in/joao-kennedy-gama)*
- GitHub: *(https://github.com/kennedyGama7/)*

---

<p align="center">

⭐ Se este projeto foi interessante para você, considere deixar uma estrela no repositório.

</p>


## 📚 Contexto

Este projeto foi desenvolvido como parte dos estudos em automação com Python, inspirado nos desafios propostos pelo curso da Dev Aprender.

Durante o desenvolvimento, realizei diversas melhorias além da implementação inicial, incluindo:

- Modularização da aplicação;
- Criação de uma arquitetura em camadas;
- Uso de `dataclass`;
- Implementação de logging;
- Centralização das configurações;
- Tratamento de exceções;
- Organização do projeto para publicação no GitHub.
