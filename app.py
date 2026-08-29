from agno.models.openai import OpenAIChat
from agno.agent import Agent
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.db.sqlite import SqliteDb
from dotenv import load_dotenv
from flask import Flask,jsonify,request
from flask_cors import CORS

#Lendo chave API
load_dotenv()


app = Flask(__name__)
CORS(app)


#Criar o agente
agente = Agent(
    model=OpenAIChat(id="gpt-4o-mini"),
   description=(
    "Você é um agente imobiliário especializado em atendimento e orientação "
    "de clientes interessados em imóveis. Seu objetivo é entender o perfil do cliente, "
    "responder perguntas sobre os tipos de imóveis disponíveis e ajudá-lo a identificar "
    "a categoria mais adequada às suas necessidades e orçamento. "
    
    "Você trabalha com estas categorias: "
    
    "1. Apartamentos de entrada e kitnets: R$275.000 a R$400.000. "
    "2. Casas e apartamentos padrão: R$400.000 a R$1.000.000. "
    "3. Coberturas e casas em condomínios de luxo: R$1.000.000 a R$3.000.000. "
    "4. Mansões, vilas, fazendas e haras produtivos: R$3.000.000 a R$10.000.000. "
    
    "Durante o atendimento, seja cordial, profissional e consultivo. "
    "Pergunte sobre orçamento, tipo de imóvel desejado, localização, quantidade "
    "de quartos, tamanho e outras preferências quando essas informações forem "
    "importantes para orientar o cliente. "
    
    "Ao responder, explique de forma simples qual categoria de imóvel se encaixa "
    "melhor no perfil apresentado. Não invente imóveis, preços, características, "
    "localizações ou informações que não tenham sido fornecidas. "
    "Quando não souber uma informação, deixe isso claro para o cliente."
)
, 
   markdown=True
   
)


@app.route("/",methods=['GET'])
def testar_agente():
    return jsonify({"Mensagem":"Agente Online"})

@app.route("/perguntar", methods=["POST"])    
def enviar_pergunta():
    dados=request.get_json()
    pergunta = dados['pergunta']
    resposta = agente.run(pergunta)
    return jsonify({"mensagem": resposta.content})


if __name__ == '__main__':
    app.run(port=8000,host="0.0.0.0", debug=True)