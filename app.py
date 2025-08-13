    
from flask import Flask, render_template, request
from text_summary import summarizer
import PyPDF2

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    rawtext = request.form['rawtext']
    summary, original_text, len_orig_text, len_summary = summarizer(rawtext)
    return render_template('summary.html', summary=summary, original_text=original_text, len_orig_text=len_orig_text, len_summary=len_summary)


@app.route('/analyze_pdf', methods=['POST'])
def analyze_pdf():
    pdf_file = request.files.get('pdf_file')
    if not pdf_file or not pdf_file.filename.endswith('.pdf'):
        return "Please upload a valid PDF file."

    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()

        rawtext = text
    summary, original_text, len_orig_text, len_summary = summarizer(rawtext)
    return render_template('summary.html', summary=summary, original_text=original_text, len_orig_text=len_orig_text, len_summary=len_summary)
  
@app.route('/privacy')
def privacy():
    return render_template('privacy.html')

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == "__main__":
    app.run(debug=True)
