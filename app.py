# importanso o flask
import random
from flask import Flask, render_template

# chamando o programa
app = Flask(__name__)

@app.route("/")
def pagina_index():
    return "<h1> Meu WebService </h1>"

@app.route("/mensagem")
def pagina_mensagem():
    return "<h1> CHORE, VOCE ESTA NO SENAI! </h1>"

@app.route("/poesia")
def pagina_poesia():
    lista_cores = ["blue",
                   "#EE82EE",
                   "#00FFFF",
                   "#9400D3"]
    cor_escolhida = random.choice(lista_cores)
    return render_template("poesia.html", cor_html = cor_escolhida)

@app.route("/historia")
def pagina_historia():
    lista_animal = ["cachorro",
                    "gato",
                    "coelho",
                    "hamster",
                    "bicho preguiça"]
    
    lista_verbo = ["cagar",
                   "correr",
                   "beijar",
                   "defecar",
                   "vomitar"]
    
    lista_objeto = ["pau",
                    "caneta",
                    "prato",
                    "mouse"]
    
    lista_lugar = ["praia",
                   "escola",
                   "casa do ex",
                   "refeitorio"]
    animal_escolhido = random.choice(lista_animal)
    verbo_escolhido = random.choice(lista_verbo)
    objeto_escolhido = random.choice(lista_objeto)
    lugar_escolhido = random.choice(lista_lugar)
    return render_template("historia.html", 
                           animal_html = animal_escolhido,
                           verbo_html = verbo_escolhido,
                           objeto_html = objeto_escolhido,
                           lugar_html = lugar_escolhido)



# rodando o programa
app.run(host="0.0.0.0",port=8080)