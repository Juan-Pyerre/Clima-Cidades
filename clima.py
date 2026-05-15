import requests # type: ignore
from requests.exceptions import JSONDecodeError

#print(resposta.status_code)
#print(resposta.json())

#print(dados.keys())
#print(dados['current_condition'])


def buscar_clima(cidade):
    try:
        resposta = requests.get(f"https://wttr.in/{cidade}?format=j1")
        dados = resposta.json()
        return dados
    except JSONDecodeError:
        return None

def exibir_clima(dados, cidade):
    temperatura_real = dados['current_condition'][0]['temp_C']
    temperatura_sensasao = dados['current_condition'][0]['FeelsLikeC']
    descricao = dados['current_condition'][0]['weatherDesc'][0]['value']
    umidade = dados['current_condition'][0]['humidity']
    print('----------------------------------------------------')
    print(f'Clima atual em {cidade}')
    print(f'Temperatura: {temperatura_real} ')
    print(f'Sensação Térmica: {temperatura_sensasao}')
    print(f'Descrição: {descricao}')
    print(f'Umidade: {umidade}')
    print('----------------------------------------------------')

pergunta = 0
while pergunta == 0:
    cidade = input("Digite o nome da sua cidade para ser exibido as informações: ")
    dados = buscar_clima(cidade)
    if dados is None:
        print("Cidade não encontrada!")
    else:    
        pergunta = 1
        exibir_clima(dados, cidade)
