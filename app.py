from flask import Flask
import redis
import os

app = Flask(__name__)

cache = redis.Redis(
    host="redis",
    port=6379,
    decode_responses=True,
)


@app.route("/")
def home():
    student = os.getenv("STUDENT_NAME", "Unknown Student")
    count = cache.incr("visits")
    return f"Hello {student}! This page has been visited {count} times."


@app.route("/info")
def info():
    student = os.getenv("STUDENT_NAME", "Unknown Student")
    return (
        f"Application: Flask + Redis visit counter<br>"
        f"Student: {student}<br>"
        f"Environment: {os.getenv('APP_ENV', 'not specified')}"
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
