from agents.supervisor import app

response = app.invoke(
    {
        "question": "Summarize today's activity."
    }
)

print(response["answer"])