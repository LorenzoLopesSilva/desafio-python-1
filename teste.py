edvs = []

contatos = [
    {
        "nome": "Lorenzo",
        "telefone": "19983659999",
        "edv": "1234",
        "email": "lorenzo@teste"
    },
    {
        "nome": "Wilson",
        "telefone": "1998070707",
        "edv": "9999",
        "email": "wilson@email"
    }
]

for i in contatos:
    edvs.append(i['edv'])

edv = input("edv: ")

index = edvs.index(edv)

print(contatos[index])


import reportlab.lib.pagesizes as pagesizes
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch


page_size = pagesizes.letter

canvas = canvas.Canvas('example.pdf')

canvas.setPageSize(page_size)

textobject = canvas.beginText(inch, 10 * inch)


for i in contatos:
    textobject.textLine("")
    textobject.textLine(f"- Contato {contatos.index(i)}")
    for a in i:
        textobject.textLine(
            f"{a}: {i[a]}"
            )

canvas.drawText(textobject)

canvas.showPage()
canvas.save()