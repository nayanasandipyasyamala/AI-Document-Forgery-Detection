from flask import Flask, request
import os

from pipeline.forgery_pipeline import run_pipeline

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    reasons = []

    if request.method == "POST":
        file = request.files["file"]

        if file:
            filepath = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(filepath)

            result, reasons = run_pipeline(filepath)

    html = """
    <html>
    <head>
        <title>Document Forgery Detection</title>

        <style>
            body {
                font-family: Arial;
                background: #e5e5e5;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }

            .card {
                background: white;
                width: 600px;
                padding: 50px;
                border-radius: 10px;
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
                text-align: center;
            }

            h1 {
                margin-bottom: 10px;
            }

            p {
                color: #555;
                margin-bottom: 20px;
            }

            button {
                padding: 10px 20px;
                border: none;
                border-radius: 6px;
                background: black;
                color: white;
                font-size: 16px;
                cursor: pointer;
            }

            button:hover {
                background: #333;
            }

            .processing {
                margin-top: 20px;
                display: none;
            }

            .spinner {
                margin: 15px auto;
                width: 35px;
                height: 35px;
                border: 4px solid #ccc;
                border-top: 4px solid black;
                border-radius: 50%;
                animation: spin 1s linear infinite;
            }

            @keyframes spin {
                0% { transform: rotate(0deg); }
                100% { transform: rotate(360deg); }
            }

            .result {
                margin-top: 25px;
                font-size: 28px;
                font-weight: bold;
            }

            .genuine {
                color: green;
            }

            .forged {
                color: red;
            }

            .reasons {
                margin-top: 15px;
                text-align: left;
                color: black;
            }

            .again-btn {
                margin-top: 25px;
                background: #444;
            }

            .again-btn:hover {
                background: #222;
            }

        </style>

        <script>
            function startProcessing() {
                document.getElementById("loader").style.display = "block";
                document.getElementById("btn").disabled = true;
            }
        </script>

    </head>

    <body>

    <div class="card">

        <h1>Document Forgery Detection</h1>
        <p>Upload a document to check if it is genuine or forged</p>
    """

    # ✅ Upload form
    if result is None:
        html += """
        <form method="POST" enctype="multipart/form-data" onsubmit="startProcessing()">
            <input type="file" name="file" required><br><br>
            <button id="btn" type="submit">Upload & Analyze</button>
        </form>

        <div id="loader" class="processing">
             Processing document...
            <div class="spinner"></div>
        </div>
        """

    # ✅ Result
    if result:
        color_class = "genuine" if result == "GENUINE" else "forged"

        html += f"""
        <div class="result {color_class}">
            {result}
        </div>

        <div class="reasons">
            <ul>
        """

        for r in reasons:
            html += f"<li>{r}</li>"

        html += """
            </ul>
        </div>

        <form method="GET">
            <button class="again-btn">Upload Another Document</button>
        </form>
        """

    html += """
    </div>
    </body>
    </html>
    """

    return html


if __name__ == "__main__":
    app.run(debug=True)