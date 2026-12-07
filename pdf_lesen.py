from pypdf import PdfReader

leser = PdfReader("/home/student/lernen/rechnung_test.pdf")
print(leser.pages[0].extract_text())
