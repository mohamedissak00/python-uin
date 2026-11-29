module = "Programmation Python"
note_cc = 14
note_projet = 12
note_examen = 15

moyenne = note_cc * 0.2 + note_projet * 0.2 + note_examen * 0.6

print("Module :", module)
print("Moyenne :", moyenne)

if moyenne >= 10:
    print("Module validé")
else:
    print("Module non validé")