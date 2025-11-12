from fasthtml.common import *

def render(contato):
    return Li(f"{contato.name} - {contato.email}",
              A("Delete", hx_delete=f"/{contato.id}", hx_swap="outerHTML"),
              target_id=f"contato-{contato.id}",
              id=f"contato-{contato.id}")
    
app,rt, contatos, Contato= fast_app(
    'contatos.db',
    live=True,
    render=render,
    id=int, 
    name=str,
    email=str,
    pk='id'
    )

def criar_contatos():
    if len(contatos())==0:
        contatos.insert(Contato(name='Manuela', email='mauria@gmail.com'))
        contatos.insert(Contato(name='Pedro', email='pedro@gmail.com'))
        
@rt('/')
def get():
    
  return Titled("Livros de contactos",
        Div(
        Ul(*contatos(), id='contatos_list'),
        H2('Adicione novo contato'), 
        Form(
            Input(name='name', placeholder='Name'),
            Input(name='email', placeholder='Email'),
            Button('Adicione', hx_post='/', target_id='contatos_list', hx_swap='beforeend')
        )
    )
    )
  
#Inserir dados
@rt('/')
def post(contato:Contato):
    contatos.insert(contato)
    return contato

#Deletar dados
@rt('/{id}')
def delete(id: int):
    contatos.delete(id)
 
    
   
    
serve()