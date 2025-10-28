from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "mysecretkey"  # Needed for flashing messages

# Home route
@app.route('/')
def home():
    return render_template('index.html')

# Projects route
@app.route('/projects')
def projects():
    projects = [
        {"name": "Flask Blog", "desc": "A blog website built with Flask"},
        {"name": "Weather App", "desc": "A Python weather app using API"},
        {"name": "Portfolio Site", "desc": "This personal portfolio site"},
    ]
    return render_template('projects.html', projects=projects)

# Contact route
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        flash("Thanks for reaching out! I’ll get back to you soon.")
        return redirect(url_for('contact'))
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
