from flask import Flask, render_template, request

app = Flask(__name__)

# O banco de dados em memória com os setores da "Caverna"
dados_bunker = {
    "seguranca": {
        "nome": "Setor de Segurança",
        "sombra": "STATUS DO PERÍMETRO: RADIAÇÃO 100%. NENHUMA VIDA DETECTADA. PORTAS TRANCADAS.",
        "enigma": "SISTEMA BLOQUEADO. Digite a senha. Dica: Qual filósofo afirmou que nossos sentidos nos enganam e disse 'Penso, logo existo'?",
        "resposta_correta": "descartes",
        "verdade": "ALERTA DE SISTEMA: Filtro de imagem desativado. A Câmera Externa 04 mostra a realidade.",
        "imagem_sombra": "sombra.jpeg",
        "imagem_verdade": "verdade.jpg",
        "audio_sombra": None,
        "audio_verdade": None
    },
    "comunicacao": {
        "nome": "Setor de Comunicação",
        "sombra": "STATUS DA ANTENA: CAPTANDO APENAS CÓDIGO MORSE DESCONHECIDO.",
        "enigma": "SISTEMA BLOQUEADO. Para calibrar a antena, responda: O que havia no fundo da caverna de Platão projetando a falsa realidade?",
        "resposta_correta": "fogo",
        "verdade": "SINAL INTERCEPTADO: Frequência de rádio externa ativada...",
        "imagem_sombra": None,
        "imagem_verdade": None,
        "audio_sombra": "sombra_morse.wav",
        "audio_verdade": "verdade.mp3" 
    },
    "arquivos": {
        "nome": "Setor de Arquivos",
        "sombra": "REGISTRO HISTÓRICO: O mundo foi destruído em 2045. O Bunker é a única salvação da humanidade.",
        "enigma": "SISTEMA DE ARQUIVOS CRIPTOGRAFADO. Qual é o nome do aluno de Sócrates que escreveu a Alegoria da Caverna?",
        "resposta_correta": "platao", 
        "verdade": "DOCUMENTO CONFIDENCIAL DESCRIPTOGRAFADO. Leia os estatutos reais do projeto:",
        "imagem_sombra": None,
        "imagem_verdade": "projeto_caverna.pdf",
        "audio_sombra": None,
        "audio_verdade": None
    }
}

@app.route('/')
def index():
    # Página inicial onde os grupos escolhem seu setor
    return render_template('index.html')

@app.route('/setor/<nome_setor>', methods=['GET', 'POST'])
def setor(nome_setor):
    if nome_setor not in dados_bunker:
        return "Setor não encontrado.", 404

    dados = dados_bunker[nome_setor]
    mensagem_erro = None
    hackeado = False

    # Por padrão, antes de hackear, o sistema prepara a ilusão (sombra)
    imagem_para_exibir = dados.get('imagem_sombra')
    audio_para_tocar = dados.get('audio_sombra')

    # Lógica de quando o aluno digita a senha
    if request.method == 'POST':
        tentativa = request.form.get('senha').strip().lower()
        if tentativa == dados['resposta_correta']:
            hackeado = True
            # Se acertou, trocamos a imagem e o áudio para a VERDADE
            imagem_para_exibir = dados.get('imagem_verdade')
            audio_para_tocar = dados.get('audio_verdade')
        else:
            mensagem_erro = "ACESSO NEGADO. Resposta incorreta."

    # Agora sim enviamos TUDO (imagem, áudio, pdf) para o HTML
    return render_template('terminal.html', 
                           dados=dados, 
                           hackeado=hackeado, 
                           erro=mensagem_erro, 
                           imagem=imagem_para_exibir, 
                           audio_para_tocar=audio_para_tocar)

if __name__ == '__main__':
    # O host='0.0.0.0' é crucial para acesso na rede local (cabo/wifi)
    app.run(host='0.0.0.0', port=5000, debug=True)