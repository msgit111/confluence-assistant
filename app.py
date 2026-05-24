from flask import Flask, request, render_template_string
import markdown
from azure_devops_reader import get_md_files
from ai_agent import build_knowledge_base, get_qa_chain
from confluence_page_reader import get_confluence_page_by_id

app = Flask(__name__)

# Build knowledge base once at startup
md_files = get_md_files()
confluence_page_ids = ["359112501", "353759207", "342697114"]  # Replace with your actual page IDs
confluence_docs = []
for pid in confluence_page_ids:
    try:
        page = get_confluence_page_by_id(pid)
        confluence_docs.append({"path": f"Confluence:{page['title']}", "content": page["content"]})
    except Exception as e:
        print(f"Failed to fetch page {pid}: {e}")

all_docs = md_files + confluence_docs
db = build_knowledge_base(all_docs)
qa_chain = get_qa_chain(db)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>ConfluenceChatbot</title>
    <style>
        body { background: #ede7e2; display: flex; flex-direction: column; align-items: center; min-height: 100vh; margin: 0; }
        .container { text-align: center; margin-top: 40px; }
        h1 { margin-top: 40px; color: #fff; }
        h2, h3 { color: #fff; }
        input[type='text'] {
            width: 500px;
            height: 40px;
            font-size: 1.0em;
            font-family: 'Segoe UI', 'Arial', sans-serif;
            color: #331e11;
            background: #f7f3ef;
            border: 2px solid #331e11;
            border-radius: 8px;
            padding: 0 16px;
            box-shadow: 0 1px 4px rgba(51,30,17,0.08);
        }
        .answer-box {
            background: #fff;
            color: #222;
            margin: 0 auto;
            width: 900px;
            padding: 16px;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.08);
            word-break: break-word;
            text-align: left;
            white-space: pre-line;
            font-family: 'Segoe UI', 'Arial', sans-serif;
        }
    </style>
</head>
<body>
    <img src="/static/logo.png" alt="QA Logo" style="height:80px; margin-top:30px;">
    <h1 style="color: #331e11; margin-top:0px;">Welcome to Confluence Chatbot</h1>
    <div class="container">
        <h3 style="color: #331e11; margin-top:80px;">How can we help you today?</h3>
        <form method="post">
            <input style="width:500px; height:40px; align:center;" type="text" name="query" required autocomplete="off">      
        </form>
        {% if answer %}
            <h3 style="color: #331e11;">Answer for: <span style="font-weight:normal; color:#1565c0;">{{ request.form.get('query', '') }}?</span></h3>
            <div class="answer-box" id="answer-box"></div>
            <script>
            const answerHTML = `{{ answer|safe }}`;
            const answerBox = document.getElementById('answer-box');
            answerBox.innerHTML = "";
            let i = 0;
            let tag = false;
            let temp = "";
            function typeWriter() {
                if (i < answerHTML.length) {
                    let char = answerHTML[i];
                    temp += char;
                    if (char === "<") tag = true;
                    if (char === ">") tag = false;
                    if (!tag && char !== ">") {
                        answerBox.innerHTML = temp;
                    }
                    i++;
                    setTimeout(typeWriter, 10); // Adjust speed here
                } else {
                    answerBox.innerHTML = answerHTML;
                }
            }
            typeWriter();
            </script>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    answer = None
    if request.method == "POST":
        query = request.form["query"]
        result = qa_chain.invoke({"query": query})
        answer_text = result.get("result", str(result))
        answer = markdown.markdown(answer_text)
    return render_template_string(HTML, answer=answer)

if __name__ == "__main__":
    app.run()
