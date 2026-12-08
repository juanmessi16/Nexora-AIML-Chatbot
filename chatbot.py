import aiml

bot = aiml.Kernel()
bot.learn("brain.aiml")

print("Chatbot AIML")
print("Ketik 'exit' untuk keluar.")

while True:
    user_input = input("Anda: ")

    if user_input.lower() == "exit":
        break

    response = bot.respond(user_input)
    print("Bot:", response)


    #perintah untuk panggil : python chatbot.py