from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>MCP Chatbot</title>
    </head>
    <body>
        <h1>Moodle AI Chatbot</h1>

        <form action="/chat" method="post">
            <input type="text" name="message" placeholder="Ask something..." style="width:300px;">
            <button type="submit">Send</button>
        </form>
    </body>
    </html>
    """

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.form["message"].lower()

    if "courses" in user_message:
        params = {
            "wstoken": TOKEN,
            "wsfunction": "core_course_get_courses",
            "moodlewsrestformat": "json"
        }

        response = requests.get(MOODLE_URL, params=params)
        courses = response.json()

        result = "<h2>Courses:</h2>"
        for c in courses:
            result += f"<p>{c['fullname']}</p>"

        return result

    elif "users" in user_message:
        return "<p>Users feature coming next </p>"

    else:
        return "<p>I don't understand </p>"

MOODLE_URL = "http://34.140.23.199/webservice/rest/server.php"
TOKEN = "d17945b937ddca10e2666eff43dd1b54"

@app.route("/courses")
def get_courses():
    params = {
        "wstoken": TOKEN,
        "wsfunction": "core_course_get_courses",
        "moodlewsrestformat": "json"
    }

    response = requests.get(MOODLE_URL, params=params)
    courses = response.json()

    html = """
    <html>
    <head>
        <title>Moodle Courses</title>
        <style>
            body { font-family: Arial; background: #f4f6f8; padding: 20px; }
            h1 { color: #333; }
            .card {
                background: white;
                padding: 15px;
                margin: 10px 0;
                border-radius: 10px;
                box-shadow: 0 2px 5px rgba(0,0,0,0.1);
            }
        </style>
    </head>
    <body>
        <h1> Moodle Courses</h1>
        {% for course in courses %}
            <div class="card">
                <h3>{{ course.fullname }}</h3>
                <p><b>Short Name:</b> {{ course.shortname }}</p>
                <p><b>ID:</b> {{ course.id }}</p>
            </div>
        {% endfor %}
    </body>
    </html>
    """

    return render_template_string(html, courses=courses)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

 
