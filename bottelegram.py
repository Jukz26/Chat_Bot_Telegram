import telebot

CHAVA_API = "8572121660:AAFmKRfNnDClCrNvaNLJIP16IF8_1C44H3A"

bot = telebot.TeleBot(CHAVA_API)


@bot.message_handler(commands=['pizza'])
def pizza(mensagem):
    bot.send_message(mensagem.chat.id, "A Pizza já está a caminho! Em breve você receberá uma deliciosa pizza em sua casa em cerca de 30 minutos. Aproveite sua refeição e se tiver mais alguma coisa que gostaria de pedir ou perguntar, fique à vontade para me enviar uma mensagem.")


@bot.message_handler(commands=['hamburger'])
def hamburger(mensagem):
    bot.send_message(mensagem.chat.id, "O Hámburger já está a caminho! Em breve você receberá um delicioso hámburger em sua casa em cerca de 30 minutos. Aproveite sua refeição e se tiver mais alguma coisa que gostaria de pedir ou perguntar, fique à vontade para me enviar uma mensagem.")


@bot.message_handler(commands=['salada'])
def salada(mensagem):
    bot.send_message(mensagem.chat.id, "Não tem salada disponível no momento, mas em breve teremos opções fresquinhas para você! Fique atento às nossas atualizações e, se tiver mais alguma coisa que gostaria de pedir ou perguntar, fique à vontade para me enviar uma mensagem. Clique aqui para iniciar o pedido: /iniciar")


@bot.message_handler(commands=['opcao1'])
def opcao1(mensagem):
    texto = """
    O que você deseja pedir? 
    /pizza Pizza
    /hamburger Hámburger
    /salada Salada """
    bot.send_message(mensagem.chat.id, texto)

@bot.message_handler(commands=['opcao2'])
def opcao2(mensagem):
    bot.send_message(mensagem.chat.id, "Lamentamos que tenha tido uma experiência ruim. Por favor, relate o ocorrido no seguinte endereço de e-mail: reclamacoes@empresa.com. Nossa equipe de atendimento ao cliente irá analisar sua reclamação e entrar em contato com você o mais breve possível para resolver a situação. Agradecemos por nos informar sobre o problema e esperamos poder melhorar nossos serviços com base no seu feedback.")

@bot.message_handler(commands=['opcao3'])
def opcao3(mensagem):
    bot.send_message(mensagem.chat.id, "Muito obrigado por enviar um abraço para a Ju! Ela certamente ficará feliz em receber seu carinho. Se tiver mais alguma coisa que gostaria de compartilhar ou perguntar, fique à vontade para me enviar uma mensagem. Estou aqui para ajudar no que for possível!")
    

def verificar_mensagem(mensagem):
    return True

@bot.message_handler(func=verificar_mensagem)
def responder(mensagem):
    texto = """Escolha uma opção para continuar (Clique no item)
    /opcao1 Fazer um pedido
    /opcao2 Faça uma reclamação
    /opcao3 Mande um abraço pra Ju!
    Caso responda alguma além dessas opções, o bot irá te responder com a mensagem de erro, ok?"""
    bot.reply_to(mensagem, texto)

bot.polling()

