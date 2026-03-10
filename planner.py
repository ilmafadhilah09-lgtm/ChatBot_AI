from openai import OpenAI

client = OpenAI(api_key="API_KEY_KAMU")


def plan_task(task):

    prompt = f"""
Buat langkah langkah untuk menyelesaikan tugas ini:

{task}

Jawab dalam list.
"""

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )

    return res.choices[0].message.content