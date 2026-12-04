
import random
import secrets
import string


def gen_emodji():
    emojis = ["😀", "😂", "🔥", "🚀", "🎮", "⚡", "🤖"]
    return random.choice(emojis)


def flip_coin():
    return random.choice(["Cara! ", "Coroa! "])


def gen_pass(pass_length):
    if not 8 <= pass_length <= 64:
        return None

    characters = string.ascii_letters + string.digits + "!@#$%&*?"

    return "".join(
        secrets.choice(characters)
        for _ in range(pass_length)
    )


def chatbot(message):
    message = message.lower()

    if "oi" in message or "ola" in message:
        return random.choice([
            "Olá! ",
            "Opa! Tudo bem?",
            "E aí! Como você está?"
        ])

    elif "tudo bem" in message:
        return "Tudo ótimo por aqui! E você?"

    elif "quem e voce" in message:
        return "Sou um bot criado em Python! "

    elif "piada" in message:
        return "Por que o computador foi ao médico? Porque estava com vírus! "

    else:
        return random.choice([
            "Interessante! Me conte mais.",
            "Não conheço esse assunto ainda!",
            "Pode explicar melhor?",
            "Boa! "
        ])
