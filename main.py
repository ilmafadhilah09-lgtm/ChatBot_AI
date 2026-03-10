import agent
import voice

print("=== JARVIS LEVEL 10000 ===")

while True:

    user = input("Kamu: ")

    if user == "voice":
        user = voice.listen()

    result = agent.run_agent(user)

    print("Jarvis:",result)

    voice.speak(result)