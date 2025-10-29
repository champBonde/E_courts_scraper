from flask import Flask, render_template, request, send_file
from scraper import fetch_causelist_as_pdf

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        state = request.form['state']
        district = request.form['district']
        court_complex = request.form['court_complex']
        court_name = request.form['court_name']
        date = request.form['date']

        pdf_path = fetch_causelist_as_pdf(state, district, court_complex, court_name, date)
        return send_file(pdf_path, as_attachment=True)
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
