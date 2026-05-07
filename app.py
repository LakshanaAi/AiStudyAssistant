from PyPDF2 import PdfReader
from flask import Flask, render_template, request,session
import nltk
from gtts import gTTS
import os
import random
from nltk.tokenize import sent_tokenize
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from transformers import pipeline

generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-small"
)

app = Flask(__name__)
app.secret_key = "studysecret"
# AI models
generator = pipeline(
    "text-generation",
    model="gpt2"
)
sentiment_model = pipeline("sentiment-analysis")


# QUIZ GENERATOR FUNCTION
def generate_quiz(text):

    sentences = sent_tokenize(text)

    questions = []

    for s in sentences[:3]:

        words = s.split()

        if len(words) > 6:

            answer = words[0]

            question = s.replace(answer, "_____")

            options = [answer]

            distractors = ["Technology", "Data", "Computer", "System"]

            while len(options) < 4:
                options.append(random.choice(distractors))

            random.shuffle(options)

            questions.append({
                "question": question,
                "options": options,
                "answer": answer
            })

    return questions

@app.route("/", methods=["GET", "POST"])
def home():

    summary = ""
    emotion = ""
    mood = "neutral"
    quiz = []
    key_points = []
    plan=[]
    section = "home"
    pdf_text =""
    explanation = ""
    voice_file = ""

    if request.method == "POST":

        text = request.form.get("text")
        action = request.form.get("action")
        section = request.form.get("section")

        #-----------------PDF--------------#

        if action == "pdf":

            file = request.files["pdf_file"]

            if file:

                reader = PdfReader(file)

                text = ""

                for page in reader.pages:
                    text += page.extract_text()

                pdf_text = text[:6000]

        # -------- explanation --------
        prompt = "Explain this study material clearly:\n\n" + pdf_text[:1500]

        result = generator(
            prompt,
            max_length=300,
            do_sample=False
        )

        explanation = result[0]["generated_text"]

        voice_file = "static/voice.mp3"

        tts = gTTS(explanation)

        tts.save(voice_file)
        # -------- key points --------

        sentences = sent_tokenize(pdf_text)
        stop_words = set(stopwords.words("english"))
        for s in sentences:

            words = word_tokenize(s)

            important_words = [
                w for w in words
                if w.lower() not in stop_words and w.isalpha()
            ]

            if len(important_words) > 6:
                key_points.append(s)

        key_points = key_points[:5]

        #-------------summary-------------#
        if action == "summary":

            prompt = "Summarize this text: " + text
            result = generator(prompt, max_length=120)
            summary = result[0]["generated_text"]


        #----------sentiment--------------#

        elif action == "sentiment":

            sentiment_result = sentiment_model(text)
            label = sentiment_result[0]["label"]

            if label == "POSITIVE":
                emotion = "I'm happy for you ❤️"
                session[mood] = "positive"

            elif label == "NEGATIVE":
                emotion = "It's okay, take it slow 🫂"
                session[mood] = "negative"

            else:
                emotion = "Balanced mood 🙂"
                session[mood] = "neutral"

        #---------------quize---------------#
        elif action == "quiz":
            quiz = generate_quiz(text)
        #--------------planner--------------#
        elif action == "planner":

            topics = request.form.get("topics")
            days_input = request.form.get("days")

            plan = []

            mood = session.get("mood", "neutral")

            print("MOOD USED:", mood)

            if topics and days_input:

                days = int(days_input)

                topic_list = [t.strip() for t in topics.split(",") if t.strip()]

                total_topics = len(topic_list)

                avg = total_topics // days
                remainder = total_topics % days

                if mood == "negative":
                    avg = 1

                if mood == "positive":
                    avg = max(2,avg+1)

                index = 0

                for d in range(days):

                    extras = 1 if d < remainder else 0
                    count = avg + extras

                    today_topics = topic_list[index:index+count]

                    if today_topics:
                        plan.append(
                            f"Day {d+1}: {', '.join(today_topics)}"
                        )
                    else:
                        plan.append(
                            f"Day {d+1}: Revision"
                        )

                    index += count

    return render_template(
        "index.html",
        summary=summary,
        emotion=emotion,
        quiz=quiz,
        section=section,
        explanation=explanation,
        pdf_text=pdf_text,
        key_points=key_points,
        voice_file=voice_file,
        plan=plan,
        mood=session.get("mood","neutral")
    )

if __name__ == "__main__":
    app.run(debug=True)