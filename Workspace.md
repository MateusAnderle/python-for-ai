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
