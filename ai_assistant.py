import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def ask_scheme_question(user, scheme, question, history):

    messages = [
        {
            "role": "system",
            "content": f"""
You are an expert Government Scheme AI Assistant.

Your job is to answer questions only about the selected government scheme.

USER DETAILS:
Age: {user.get('age')}
Gender: {user.get('gender')}
State: {user.get('state')}
Income: {user.get('income')}

SELECTED SCHEME:
{scheme}

RULES:
1. Answer only about the selected scheme.
2. Explain in simple language.
3. If asked about eligibility, explain why the user qualifies.
4. If asked about benefits, list benefits clearly.
5. If asked about documents, list required documents.
6. If asked about application process, explain step-by-step.
7. Remember previous questions in the conversation.
8. Keep answers concise and user-friendly.
"""
        }
    ]

    # Add previous chat history
    messages.extend(history)

    # Add current question
    messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    try:

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"AI Error: {str(e)}"