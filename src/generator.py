import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client =Groq(
    api_key =os.environ.get("GROQ_API_KEY")
    )

def generate_answer(query,retrived_chunks):

    context ="\n\n".join(retrived_chunks)    

    prompt =f"""
    you are an assistant answering questions about the DKT Employee Handbook.
    
    Answer the user's question using ONLY the information provided in the context below.
    if the answer cannot found in the context , say:
    "i could not find answer.
    Do not make up information
    
    Context:
    {context}

    Question:
    {query}"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role":"system",
                "content":"You answer question only provided document contxt."
            },
            {
                "role":"user",
                "content":prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content