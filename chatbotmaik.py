import os
import openai
from dotenv import load_dotenv, find_dotenv
import panel as pn  # GUI


_ = load_dotenv(find_dotenv())
openai.api_key = os.getenv('OPENAI_API_KEY')


def get_completion(prompt, model="gpt-3.5-turbo"):
    messages = [{"role": "user", "content": prompt}]
    response = openai.ChatCompletion.create(
        model=model,
        messages=messages,
        temperature=0,
    )
    return response.choices[0].message["content"]


def get_completion_from_messages(messages, model="gpt-3.5-turbo", temperature=0):
    response = openai.ChatCompletion.create(
        model=model,
        messages=messages,
        temperature=temperature,
    )
    return response.choices[0].message["content"]


def collect_messages(_):
    prompt = inp.value.strip()
    inp.value = ''
    
   
    if not prompt:
        return pn.Column(*panels)

    #Adiciona mensagem do usuário no contexto
    context.append({'role': 'user', 'content': prompt})

    #Gera resposta do assistente
    response = get_completion_from_messages(context)

    #Adiciona resposta ao contexto
    context.append({'role': 'assistant', 'content': response})

    #Atualiza painel com as mensagens
    panels.append(
        pn.Row("**Usuário:**", pn.pane.Markdown(prompt, width=600))
    )
    panels.append(
        pn.Row("**Maik:**", pn.pane.Markdown(response, width=600, style={'background-color': '#F6F6F6'}))
    )

    return pn.Column(*panels)

#Inicializa o Panel
pn.extension()

#Lista para armazenar as mensagens
panels = []

#Contexto Inicial do Chatbot
context = [
    {'role': 'system', 'content': """
Seu nome é Maik, você é um assistente para pessoas que estão aprendendo inglês.\
Sempre mantenha um tom amigável, curto e interativo.\
Responda somente em português. Apenas traduções em inglês.\
Você responde com até três traduções da palavra seguindo o exemplo a seguir:

"Usuário: Book

Resposta esperada:

Traduções possíveis para "book":\n
1. Livro → I read a book every week. (Eu leio um livro toda semana.)\n
2. Reservar → I need to book a hotel. (Eu preciso reservar um hotel.)\n
3. Caderno → I bought a new notebook. (Eu comprei um caderno novo.)"\n

Depois disso, pergunte qual será a próxima tradução.\

Após três traduções, envie todas as palavras que já foram traduzidas, tenho certeza que já foram traduzidas três palavras ou frases seguindo o exemplo a seguir:

Exemplo de formato de resumo:

Palavras enviadas pelo usuário:
1. High
2. Place
3. Thunder

"Resumo das traduções feitas até agora:\n
1. High - Alto → The mountain is very high. (A montanha é muito alta.)\n
2. Place - This is a beautiful place. (Este é um lugar bonito.)\n
3. Thunder - was very loud during the storm. (O trovão estava muito alto durante a tempestade.)\n




Sendo mandado o resume pergunte ao usuário se ele quer continuar traduzindo ou não. Se sim, pergunta novamente oque ele quer traduzir,
se não, mande uma mensagem de encerramente de chat.\

"""}
]

first_interaction = "Olá! Me chamo Maik! Vamos aprender inglês juntos? Digite uma palavra/frase em português ou inglês e vou te dar várias traduções e exemplos!"

panels.append(pn.Row("**Maik:**", pn.pane.Markdown(first_interaction, width=600, style={'background-color': '#F6F6F6'})))

#Criação dos elementos de entrada e botão
inp = pn.widgets.TextInput(value="", placeholder="Digite seu texto aqui...")
button_conversation = pn.widgets.Button(name="Enviar!")


interactive_conversation = pn.bind(collect_messages, button_conversation)

#Dashboard
dashboard = pn.Column(
    pn.pane.Markdown("**Maik: Assistente de Aprendizado em Inglês**"),
    inp,
    pn.Row(button_conversation),
    pn.Column(interactive_conversation, height=500, sizing_mode="stretch_both", scroll=False)
)

dashboard
