import requests
from bs4 import BeautifulSoup
import pdfkit
import os

def fetch_causelist_as_pdf(state, district, court_complex, court_name, date):
    # Example URL construction (adjust according to actual site logic)
    url = f"https://services.ecourts.gov.in/ecourtindia_v6/?p=cause_list/&state={state}&district={district}&courtComplex={court_complex}&courtName={court_name}&date={date}"
    
    response = requests.get(url)
    if response.status_code != 200:
        raise Exception("Failed to fetch cause list webpage")
    
    soup = BeautifulSoup(response.text, 'html.parser')

    # Locate the cause list section - adjust selector based on website HTML
    cause_list_html = str(soup.find('div', {'id': 'causeListContainer'}))

    # Save HTML temporarily
    temp_html = 'temp_causelist.html'
    with open(temp_html, 'w', encoding='utf-8') as f:
        f.write(cause_list_html)

    # Convert HTML to PDF using pdfkit
    pdf_filename = f'CauseList_{court_name}_{date}.pdf'
    pdfkit.from_file(temp_html, pdf_filename)

    # Clean up temp html
    os.remove(temp_html)

    return pdf_filename
