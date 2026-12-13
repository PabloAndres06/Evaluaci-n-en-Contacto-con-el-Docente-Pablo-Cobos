import random

facil = ["casa", "perro", "gato", "mesa", "libro"]
medio = ["computadora", "elefante", "montaña", "ventana", "planeta"]
dificil = ["programacion", "arquitectura", "electricidad", "extraordinario", "hipopotamo"]

fallos_por_dificultad = {
    "Fácil": [],
    "Medio": [],
    "Difícil": [],
}

bonus_dificultad = {"Fácil": 0, "Medio": 50, "Difícil": 100}

print("=========Bienvenido al juego del ahorcado=========")
nombre = input("ingresa tu nombre: ")
puntaje_total = 0
print("hola", nombre)
print("Juego del ahorcado")
print("Presiona 1 para continuar o 2 para salir")

while True:
    opcion = int(input("ingresa el número: "))

    if opcion == 1:
        print("Selecciona la dificultad")
        print("4. Fácil")
        print("5. Medio")
        print("6. Difícil")
        dificultad = int(input("Selecciona una dificultad: "))

        if dificultad == 4:
            nombre_dif = "Fácil"
            banco = facil
        elif dificultad == 5:
            nombre_dif = "Medio"
            banco = medio
        elif dificultad == 6:
            nombre_dif = "Difícil"
            banco = dificil
        else:
            print("dificultad no válida")
            continue

        print(f"Has seleccionado la dificultad {nombre_dif.lower()}")

        if fallos_por_dificultad[nombre_dif]:
            print(f"Palabras que llevas mal en {nombre_dif}: {', '.join(fallos_por_dificultad[nombre_dif])}")
        else:
            print(f"Aún no tienes palabras mal en {nombre_dif}.")

        palabra_secreta = random.choice(banco)
        intentos = 6
        puntaje = 0
        gano = False

        letras_unicas = list(set(palabra_secreta))
        letras_adivinadas = set(random.sample(letras_unicas, min(2, len(letras_unicas))))
        letras_falladas = set()

        while intentos > 0:
            progreso = " ".join(
                letra if letra in letras_adivinadas else "_"
                for letra in palabra_secreta
            )
            print(f"\nPalabra: {progreso} | Intentos restantes: {intentos}")

            if all(letra in letras_adivinadas for letra in palabra_secreta):
                print(f"¡Bien hecho, {nombre}! Adivinaste '{palabra_secreta}'.")
                gano = True
                break

            intento = input("Ingresa una letra o escribe la palabra completa (o 'pausa'): ").strip().lower()

            if not intento:
                print("No ingresaste nada.")
                continue

            if len(intento) > 1:
                if intento == "pausa":
                    print("\n====== MENÚ DE PAUSA ======")
                    print("1. Continuar partida")
                    print("2. Salir de la partida")
                    opcion_pausa = input("Selecciona una opción: ")
                    if opcion_pausa == "1":
                        print("Continuemos jugando.")
                        continue
                    elif opcion_pausa == "2":
                        print("Saliendo de la partida...")
                        break
                    else:
                        print("Opción no válida. Continuando la partida.")
                        continue

                if intento == palabra_secreta:
                    print(f"¡Excelente, {nombre}! Adivinaste la palabra completa: '{palabra_secreta}'.")
                    gano = True
                    break
                else:
                    intentos -= 1
                    print(f"'{intento}' no es la palabra secreta.")
            else:
                if intento in letras_adivinadas or intento in letras_falladas:
                    print("Ya habías revelado o intentado esa letra.")
                elif intento in palabra_secreta:
                    letras_adivinadas.add(intento)
                    puntaje += 20
                    print("¡Letra correcta!")
                    print("Puntaje actual:", puntaje)
                else:
                    letras_falladas.add(intento)
                    intentos -= 1
                    print("Letra incorrecta.")
        else:
            print(f"\nSe acabaron los intentos. La palabra era: {palabra_secreta}")
            if palabra_secreta not in fallos_por_dificultad[nombre_dif]:
                fallos_por_dificultad[nombre_dif].append(palabra_secreta)

        if gano:
            puntaje += 100 + bonus_dificultad[nombre_dif]
            print("Puntaje final:", puntaje)
            puntaje_total += puntaje
            print("Puntaje acumulado:", puntaje_total)

        print("\nPresiona 1 para jugar otra vez o 2 para salir")

    elif opcion == 2:
        print("gracias por jugar")
        print("Tu puntaje total fue:", puntaje_total)
        break

    else:
        print("opción no válida")



