# Prática TDD 5

Desafio técnico para os alunos da disciplina "Desenvolvimento Web 3"




No ambiente Linux:

```console
git clone https://github.com/orlandosaraivajr/Pratica_TDD_5.git
cd Pratica_TDD_5/
virtualenv -p python3 venv
source venv/bin/activate
pip install -r requirements.txt
cd linkpedia/
python manage.py migrate
python manage.py test
coverage run --source='.' manage.py test 
coverage html
python manage.py createsuperuser
python manage.py runserver
```

No ambiente Windows:

```console
git clone https://github.com/orlandosaraivajr/Pratica_TDD_5.git
cd Pratica_TDD_5/
virtualenv venv
cd venv
cd scripts
activate.bat
cd ..
cd ..
pip install -r requirements.txt
cd linkpedia/
python manage.py migrate
python manage.py test
coverage run --source='.' manage.py test 
coverage html
python manage.py createsuperuser
python manage.py runserver

```

# Agenda de links - TDD/Django

<img width="1024" height="559" alt="37bd5271-166f-4feb-97fd-18a0a23e66d0" src="https://github.com/user-attachments/assets/35d18690-2c46-4cc6-a58b-1727c48710ad" />





# Sobre o projeto


Este é um projeto de uma Agenda de Links desenvolvido em Python utilizando o framework Django. O objetivo principal do projeto foi aplicar os conceitos de Desenvolvimento Orientado a Testes (TDD), garantindo que todas as funcionalidades fossem validadas por testes automatizados antes ou durante a sua implementação.

## Funcionalidades Implementadas

O projeto conta com um CRUD completo para o gerenciamento de links, incluindo:
- **Cadastro:** Novas views e templates para cadastrar títulos, URLs e observações.
- **Listagem:** Tela estilizada para visualizar todos os links salvos no banco de dados.
- **Atualização:** Sistema para editar as informações de links existentes.
- **Exclusão:** Funcionalidade para remover links da agenda.
- **Interface Visual:** Criação de templates HTML integrados com Bootstrap para todas as páginas.

## Tecnologias Utilizadas

- Python
- Django
- Bootstrap (Interface Visual)
- Coverage (Medição de cobertura de testes)

## Como Rodar os Testes do Projeto

Para garantir que todas as views, rotas e regras de negócio estão funcionando corretamente, execute o comando abaixo no terminal:

```bash
python manage.py test core
