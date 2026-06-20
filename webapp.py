from flask import Flask, render_template_string

app = Flask(__name__)

# This is a clean HTML template using Bootstrap UI for a professional look
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>InternSpark Task 4</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">

    <nav class="navbar navbar-expand-lg navbar-dark bg-dark shadow-sm">
        <div class="container">
            <a class="navbar-brand" href="/">My Flask App</a>
            <div class="navbar-nav">
                <a class="nav-link active" href="/">Home</a>
                <a class="nav-link" href="/about">About Task</a>
            </div>
        </div>
    </nav>

    <div class="container my-5 text-center">
        <div class="p-5 mb-4 bg-white rounded-3 shadow-sm border">
            {{ content | safe }}
        </div>
    </div>

    <footer class="text-center text-muted py-4 mt-auto">
        <p>&copy; 2026 Python Internship | InternSpark Task 4</p>
    </footer>

</body>
</html>
"""

# 1. Route for the Home Page
@app.route('/')
def home():
    home_html = """
    <h1 class="display-5 fw-bold text-primary">Welcome to My Flask Web App!</h1>
    <p class="col-md-8 fs-5 mx-auto text-secondary mt-3">
        This mini web application is built successfully using Python and Flask routing.
    </p>
    <a href="/about" class="btn btn-primary btn-lg px-4 mt-3">Learn More About This Task</a>
    """
    return render_template_string(HTML_TEMPLATE, content=home_html)

# 2. Route for the About Page
@app.route('/about')
def about():
    about_html = """
    <h1 class="display-5 fw-bold text-success">About This Project</h1>
    <p class="col-md-8 fs-5 mx-auto text-secondary mt-3">
        This is <strong>Task 4</strong> of the Python Developer Internship requirements. 
        It demonstrates backend development, custom URL routing, and Bootstrap UI integration.
    </p>
    <a href="/" class="btn btn-outline-secondary btn-lg px-4 mt-3">Back to Home</a>
    """
    return render_template_string(HTML_TEMPLATE, content=about_html)

if __name__ == '__main__':
    # Start the local development server
    app.run(debug=True)