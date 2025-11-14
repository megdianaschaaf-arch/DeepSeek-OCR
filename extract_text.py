import fitz

doc = fitz.open('/vercel/sandbox/uploads/Seguros Patrimoniales.pdf')
text = ''
for page in doc:
    text += page.get_text()
print(text)