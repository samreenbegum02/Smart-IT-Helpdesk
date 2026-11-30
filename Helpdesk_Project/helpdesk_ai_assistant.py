import json

faq = {
    "reset password": "Go to portal and click Forgot Password.",
    "vpn issue": "Reconnect VPN and verify credentials.",
    "email problem": "Check Outlook settings and internet connection."
}

def assistant(query):
    query = query.lower()

    for key in faq:
        if key in query:
            return faq[key]

    return "Please create a helpdesk ticket."

print("SMART IT HELPDESK ASSISTANT")
print("Type exit to stop")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("Assistant stopped.")
        break

    print("Bot:", assistant(question))