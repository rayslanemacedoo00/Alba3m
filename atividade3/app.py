from flask import Flask, render_template, request, json

app = Flask(__name__)

#index
@app.route('/')
def index():
    return render_template('index.html')

#questao 01
# Rota dinâmica: recebe o idioma na URL (/shakespeare/en ou /shakespeare/pt) 
@app.route('/shakespeare/<idioma>')
def shakespeare(idioma):
    # Verifica se o idioma informado foi "en" (inglês)
    if idioma == 'en':
        # Renderiza (abre) o arquivo ingles.html dentro da pasta templates
        return render_template('ingles.html')
    # Se não for "en", verifica se foi "pt" (português)
    elif idioma == 'pt':
        # Renderiza (abre) o arquivo portugues.html dentro da pasta templates
        return render_template('portugues.html')
    # Se não for nem "en" nem "pt", cai neste bloco
    else:
        # Retorna uma mensagem simples de texto no navegador
        return "Idioma desconhecido"

#questao 02
# Mostra o formulário para o usuário informar idade
@app.route('/permissaoparadirigir')
def permissaoparadirigir():
    return render_template('permissaoparadirigir.html')

@app.route('/verificarpermissao')
def verificarpermissao():
     # request.args porque o formulário está com method="get"
    # pega o parâmetro idade da URL e converte para int
    idade = int(request.args.get('idade'))
    # Verifica se pode dirigir
    if idade >= 18:
      # Retorna HTML em string multilinha com mensagem + imagem
        return """
        <h2>Você já tem permissão para dirigir</h2>
        <img src="/static/motorista.jpeg" alt="Pessoa dirigindo um carro" width="400">
        """
    else:
      # Retorna HTML em string multilinha com mensagem + imagem
        return """
        <h2>Você não tem permissão para dirigir</h2>
        <img src="/static/carona.jpeg" alt="Pessoa pedindo carona" width="400">
        """

#questao 03
# Primeira rota aceita /criarquestoes ou /criarquestoes/ sem parâmetro
@app.route('/criarquestoes', defaults={'n': 1})
@app.route('/criarquestoes/', defaults={'n': 1})
# Segunda rota aceita /criarquestoes/<n> com n inteiro
@app.route('/criarquestoes/<int:n>')
def criarquestoes(n):
    if n < 1:
        n = 1
    return render_template('criarquestoes.html', n=n)

# Recebe as questões enviadas pelo formulário
@app.route('/exibirquestoes', methods=['POST'])
def exibirquestoes():
  # Pega todos os inputs com name="questao" e cria lista
  questoes = request.form.getlist('questao')
   # Exibe no template de saída
  return render_template('exibirquestoes.html', questoes=questoes)

#questao 04
@app.route('/fazeravaliacao', methods=['GET'])
def fazeravaliacao():
  return render_template('fazeravaliacao.html')

@app.route('/recebeavaliacao', methods=['POST'])
def recebeavaliacao():
    # Lê os dados enviados pelo formulário
    nome = request.form.get('nome')
    nota = int(request.form.get('nota'))  # converte para inteiro
    comentario = request.form.get('comentario')
    # Gera uma string com a quantidade de estrelas da nota
    estrelas = "★" * nota
    # Envia tudo para o template
    return render_template(
        'recebeavaliacao.html',
        nome=nome,
        comentario=comentario,
        estrelas=estrelas
    )

#questao 05
@app.route('/avaliacoes', methods=['GET'])
def avaliacoes():
    # Abre o arquivo JSON que está na pasta static.
    # encoding="utf-8" garante leitura correta de acentos.
    arquivo = open("static/dados.json", encoding="utf-8")

    # Converte o conteúdo JSON em estrutura Python (lista/dicionário),
    # para podermos enviar esses dados ao template.
    dados = json.load(arquivo)

    return render_template('avaliacoes.html', dados=dados)