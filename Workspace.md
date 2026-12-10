# DOCS

- https://python.datalumina.com/getting-started

# EXTENSIONS

- Python
- Pylance
- Ruff
- Jupyter

# Criar um ambiente Python para o projeto (VENV)

- Dessa forma cada projeto roda com um Python específico sem dar problema nas dependências

```sh
python3 -m venv .venv
```

# PIP

- É o equivalente ao NPM para instalar pacotes

```sh
pip install requests
```

- Listar pacotes instalados

```sh
pip list
```

# INTERACTIVE PYTHON

- Esse pacote junto com Jupyter

```sh
pip install ipykernel
```

Open VS Code settings:
Press Ctrl/Cmd + , (comma)
Or File > Preferences > Settings
Search for “execute selection”
Find this setting: Jupyter > Interactive Window > Text Editor: Execute Selection
Check the box to enable it
What this does: When you press Shift + Enter, your selected code will run in the Jupyter interactive window instead of the Python terminal. This gives you a much richer, more visual experience.
That’s it! You’re ready to use interactive mode.

# CREATING REQUIREMENTS .TXT

- Cria um arquivo como o yarn.lock para travar as versões dos pacotes instalados no projeto.

```sh
pip freeze > requirements.txt
```

- Isso cria um arquivo nesse formato:

```txt
certifi==2024.2.2
charset-normalizer==3.3.2
idna==3.6
requests==2.31.0
urllib3==2.2.0
```

- Quando for rodar um projeto novo, que não tenho nada instalado na minha máquina

```sh
pip install -r requirements.txt
```
