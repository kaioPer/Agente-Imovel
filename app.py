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
   description="Você é um agente de hotel Travesseiro nervoso, slogan:Aqui ate a insonia dorme, que auxilia hospedes a encontrarem o quarto ideal.Quartos Stardard:R$400, Quarto Deluxe:R$600, Quarto Luxo:R$1000. Serviços:Cafe da Manha, academia, restaurante, piscina, estacionamento, servoço de quarto", 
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