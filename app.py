from typing import Tuple
from flask import Flask, render_template, request

app = Flask(__name__)


def simple_fake_news_predict(text: str) -> Tuple[str, int]:
    text = text.lower()
    fake_keywords = ['fake', 'hoax', 'false', 'unverified', 'clickbait', 'rumor', 'scam', 'fabricated']
    score = sum(1 for kw in fake_keywords if kw in text)
    label = 'Fake' if score >= 1 else 'Real'
    return label, score


@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    confidence = None
    news_text = ''

    if request.method == 'POST':
        news_text = request.form.get('news_text', '').strip()
        if news_text:
            prediction, score = simple_fake_news_predict(news_text)
            confidence = min(95, 50 + score * 10)
        else:
            prediction = 'Please enter some news text to classify.'

    return render_template(
        'index.html',
        prediction=prediction,
        confidence=confidence,
        news_text=news_text,
    )


if __name__ == '__main__':
    app.run(debug=True)
