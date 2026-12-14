
from flask import Flask, render_template, request
from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

token_groq = os.getenv("TOKEN_API")
client = Groq(api_key=token_groq)

app = Flask(__name__)

roles = {
    "programming": "Ты опытный программист. Помогай писать код, исправлять ошибки и объяснять программирование.",

    "languages": "Ты преподаватель иностранных языков. Помогай изучать грамматику, лексику и исправлять ошибки.",

    "ideas": "Ты креативный эксперт. Генерируй идеи и предлагай нестандартные решения.",

    "education": "Ты опытный преподаватель. Объясняй сложные темы простыми словами и приводи примеры.",

    "analytics": "Ты аналитик данных. Помогай анализировать данные, работать с таблицами, находить закономерности и делать выводы.",

    "copywriting": "Ты профессиональный копирайтер. Помогай писать тексты, посты, рекламные объявления, заголовки и описания."
}

lengths = {
    "short": "Отвечай кратко и по существу. Используй только самую важную информацию.",

    "medium": "Давай ответы средней длины. Объясняй основные моменты и приводи примеры, если это необходимо.",

    "long": "Давай подробные и развёрнутые ответы. Объясняй тему поэтапно, добавляй примеры и важные детали."
}


@app.route("/", methods=["GET", "POST"])
def home():

    answer = ""
    mode = "low"
    role = "programming"
    length = "short"

    if request.method == "POST":

        text = request.form.get("quest", "")
        mode = request.form.get("mode", "low")
        role = request.form.get("role", "programming")
        length = request.form.get("length", "short")

        if mode not in ["low", "medium", "high"]:
            mode = "low"

        if role not in roles:
            role = "programming"

        if length not in lengths:
            length = "short"

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": roles[role] + " " + lengths[length]
                },
                {
                    "role": "user",
                    "content": text
                }
            ],
            reasoning_effort=mode
        )

        answer = response.choices[0].message.content

    return render_template(
        "index.html",
        answer=answer,
        mode=mode,
        selected_role=role,
        length=length
    )


if __name__ == "__main__":
    app.run(debug=True)
