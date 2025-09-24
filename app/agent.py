from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
import requests
import json

def consulta_cnpj(cnpj: str):
    """Esta função atende as requisições de consuta para CNPJ, 
    ela só é chamado quando o usuário digitar por cnpj"""
    
    browser = requests.get('https://www.receitaws.com.br/v1/cnpj/' + cnpj, verify=False)
    resp = json.loads(browser.text)
    nome = resp['nome']
    porte = resp['porte']
    cep = resp['cep']
    logradouro = resp['logradouro']
    numero = resp['numero']
    bairro = resp['bairro']
    municipio = resp['municipio']
    uf = resp['uf']
    cnae = resp['atividade_principal']
    email = resp['email']
    situacao = resp['situacao']
    data = resp['data_situacao']
    motivo_situacao = resp['motivo_situacao']
    simples = resp['simples']
    
    return (str(nome) + '|' + str(porte) + '|' + str(cep) + '|' + str(logradouro) + '|' + 
                    str(numero) + '|' + str(bairro) + '|' + str(municipio) + '|' + str(uf) + '|' + str(cnae)
                    + '|' + email + '|' + situacao + '|' + data + '|' + motivo_situacao + '|' + str(simples))

base_agent = Agent(
    name='root_agent',
    description='Um assistente útil para perguntas dos usuários.',
    instruction=('Responda às perguntas dos usuários da melhor maneira que puder.'),
    model= LiteLlm(model="ollama_chat/llama3.2:3b"),
    tools=[consulta_cnpj]
)

root_agent = base_agent