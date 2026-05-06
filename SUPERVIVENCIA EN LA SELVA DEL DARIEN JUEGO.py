def start_game():
    # - NIVEL 1 -                          Juego Creado por: Mauricio Corona
    print("🌿 SUPERVIVENCIA EN LA SELVA DEL DARIÉN 🌿")
    print("=" * 50 + "\n")
    print("🧑‍ Eres un migrante Venezolano valiente. Te encuentras en la entrada de la selva del Darién, intentando llegar a los Estados Unidos. 🌳")
    print("Tu misión es llegar a los Estados Unidos a través de esta peligrosa selva.")
    print("💨 El aire es húmedo y lleno de sonidos de la Selva. Tu misión es sobrevivir y cruzar la frontera. 🇺🇸")
    print(" Llevas contigo una BRÚJULA para orientarte y un CUCHILLO para defenderte. 🗡️\n")

    decision1 = input("¿Qué preparas primero? ¿La BRÚJULA 🔦 o el CUCHILLO 🗡️? > ").lower()

    if decision1 == "brujula":
        # --- NIVEL 2 (Ruta de la Brújula) ---
        print(
            "\n  Usas la brújula para Guiarte. Ves dos Caminos: uno hacia el NORTE, siguiendo un río, y otro hacia el ESTE, a través de Un Monte Alto.\n")
        print(
            "⬆️ NORTE: Sigue el río, podría haber agua y comida.\n➡️ ESTE: Atraviesa el Monte Alto, más directo pero peligroso.\n")

        decision2 = input("¿Qué Camino tomas? ¿NORTE ⬆️, ESTE ➡️ o SUR ⬇️ (volver atrás)? > ").lower()

        if decision2 == "norte":
            # --- NIVEL 3 ---
            print(
                "\n  Sigues el río hacia el norte. El agua fluye rápidamente. Ves Mango en los árboles cercanos.\n")
            print(" Hay Mangos maduros, pero también ves huellas de animales.\n")

            decision3 = input("¿Qué haces? ¿AGARRAS los Mangos , SIGUES el río  o CRUZAS el río ? > ").lower()

            if decision3 == "agarras":
                # --- NIVEL 4 ---
                print(
                    "\n Agarras los Mangos. Son Sabrosos y te dan energía. Sigues adelante y encuentras un campamento abandonado.\n")
                print(" Hay una tienda de campaña y provisiones.\n")

                decision4 = input(
                    "¿Qué haces? ¿EXPLORAS el campamento , DESCANSAS aquí o SIGUES adelante ️? > ").lower()

                if decision4 == "exploras":
                    # --- NIVEL 5 ---
                    print(
                        "\n Encuentras un mapa antiguo en el campamento. Te muestra rutas seguras a través de la selva.\n")
                    print(" Con el mapa, evitas trampas naturales.\n")

                    decision5 = input(
                        "¿Qué decides? ¿SIGUES el mapa , LO IGNORAS o LO COMPARTES con otros viajeros ? > ").lower()

                    if decision5 == "sigues":
                        # --- NIVEL 6 ---
                        print("\n El mapa te lleva a un pueblo escondido. Los Indigenas te ofrecen ayuda.\n")
                        print(" Te dan comida y te guían.\n")

                        decision6 = input(
                            "¿Qué eliges? ¿ACEPTAS la ayuda , RECHAZAS y sigues solo o PREGUNTAS por la frontera ? > ").lower()

                        if decision6 == "aceptas":
                            # --- NIVEL 7 ---
                            print(
                                "\n  Los locales te ayudan a cruzar un río peligroso. Llegas a una zona más segura.\n")
                            print(" El río está lleno de cocodrilos.\n")

                            decision7 = input(
                                "¿Cómo cruzas? ¿EN CANOA , NADANDO o CON AYUDA de los Indigenas ? > ").lower()

                            if decision7 == "canoa":
                                # --- NIVEL 8 ---
                                print("\n Cruzas en canoa. Ves animales salvajes a lo lejos.\n")
                                print(" Hay jaguares en la zona.\n")

                                decision8 = input(
                                    "¿Qué haces? ¿EVITAS los jaguares , LOS ENFRENTAS o BUSCAS refugio ? > ").lower()

                                if decision8 == "evitas":
                                    # --- NIVEL 9 ---
                                    print("\n Evitas a los jaguares y encuentras un Camino hacia la frontera.\n")
                                    print("🇵🇦 Estás cerca de Panamá.\n")

                                    decision9 = input(
                                        "¿Cómo Haces? ¿SIGUES el Camino ️, ESPERAS refuerzos o CRUZAS de noche ? > ").lower()

                                    if decision9 == "sigues":
                                        # --- NIVEL 10 ---
                                        print("\n  Sigues el Camino y cruzas la frontera exitosamente.\n")
                                        print("🇺🇸 ¡HAS LLEGADO A LOS ESTADOS UNIDOS!🏆\n")
                                    elif decision9 == "esperas":
                                        print("\n Esperas refuerzos, pero llegan traficantes. Te capturan.\n")
                                        print("☠️ FIN DEL JUEGO. Tu aventura termina aquí. ☠️\n")
                                    elif decision9 == "cruzas":
                                        print("\n  Cruzas de noche, pero te pierdes. Nunca llegas.\n")
                                        print("☠️ FIN DEL JUEGO. La selva te reclama. ☠️\n")
                                    else:
                                        print(
                                            " Respuesta no válida. Te pierdes en la frontera. FIN DEL JUEGO. \n")
                                elif decision8 == "enfrentas":
                                    print("\n🗡️ Intentas enfrentar a los jaguares, pero son demasiados. Te atacan.\n")
                                    print("☠️ FIN DEL JUEGO. La Selva es implacable. 💀 \n")
                                elif decision8 == "buscas":
                                    print("\n Buscas refugio, pero encuentras una trampa. Caes.\n")
                                    print("☠️ FIN DEL JUEGO. No hay escapatoria. 💀 \n")
                                else:
                                    print(" Respuesta no válida. Los jaguares te sorprenden. FIN DEL JUEGO. 💀\n")
                            elif decision7 == "nadando":
                                print("\n ️ Intentas nadar, pero los cocodrilos te Muerden.\n")
                                print("💀 FIN DEL JUEGO. El río es mortal. ️\n")
                            elif decision7 == "ayuda":
                                print("\n Con ayuda, cruzas seguro. Pero los Indigenas te traicionan.\n")
                                print("💀 FIN DEL JUEGO. La confianza ciega es peligrosa. 💀 \n")
                            else:
                                print(" Respuesta no válida. Caes al río. FIN DEL JUEGO. \n")
                        elif decision6 == "rechazas":
                            print("\n Sigues solo y te pierdes en la selva.\n")
                            print("☠️ FIN DEL JUEGO. La soledad es tu enemiga. 💀️\n")
                        elif decision6 == "preguntas":
                            print("\n Preguntas y te dan información falsa. Vas en dirección equivocada.\n")
                            print("☠️ FIN DEL JUEGO. La desinformación te mata. 💀 \n")
                        else:
                            print(" Respuesta no válida. Los Indigenas te abandonan. FIN DEL JUEGO. 💀\n")
                    elif decision5 == "ignoraras":
                        print("\n Ignoras el mapa y caes en una trampa natural.\n")
                        print("☠️ FIN DEL JUEGO. Sin guía, estás perdido. 💀️\n")
                    elif decision5 == "compartes":
                        print("\n Compartes el mapa, pero otros te roban tus provisiones.\n")
                        print("☠️ FIN DEL JUEGO. La generosidad te deja vulnerable. 💀️\n")
                    else:
                        print(" Respuesta no válida. El mapa se pierde. FIN DEL JUEGO. \n")
                elif decision4 == "descansas":
                    print("\n Descansas, pero te despiertas rodeado de insectos venenosos.\n")
                    print("☠️ FIN DEL JUEGO. La selva no perdona. 💀️\n")
                elif decision4 == "sigues":
                    print("\n Sigues adelante y encuentras un río con la Corriente Fuerte.\n")
                    print("☠️ FIN DEL JUEGO. Sin ayuda, no puedes cruzar. 💀️\n")
                else:
                    print(" Respuesta no válida. El campamento colapsa. FIN DEL JUEGO. 💀\n")
            elif decision3 == "sigues":
                print("\n🚶‍♂️ Sigues el río y encuentras un pueblo Peligroso.\n")
                print("☠️ FIN DEL JUEGO. Los Indigenas te rechazan. 💀️\n")
            elif decision3 == "cruzas":
                print("\n  Cruzas el río, pero la corriente te lleva.\n")
                print("☠️ FIN DEL JUEGO. El agua es traicionera. 💀️\n")
            else:
                print("😵 Respuesta no válida. Los animales te atacan. FIN DEL JUEGO. \n")
        elif decision2 == "este":
            print("\n➡️ Atraviesas el Monte Alto. Es difícil, pero encuentras un atajo.\n")
            print("🌿 El Monte es Alto, pero ves luz al final.\n")

            decision3 = input(
                "¿Qué haces? ¿CORRES hacia la luz 🏃‍♂️, TE DETIENES a descansar o BUSCAS agua 💧? > ").lower()

            if decision3 == "corres":
                print("\n Corres y caes en un pozo Escondido.\n")
                print("☠️ FIN DEL JUEGO. La prisa te mata. ️\n")
            elif decision3 == "detienes":
                print("\n Descansas y te encuentras con otros migrantes.\n")
                print(" Te ayudan a llegar a la frontera.\n")
                print("🇺🇸 ¡HAS LLEGADO A LOS ESTADOS UNIDOS! 🎉🏆\n")
            elif decision3 == "buscas":
                print("\n💧 Encuentras agua contaminada y te enfermas.\n")
                print("☠️ FIN DEL JUEGO. La sed te derrota.☠️\n")
            else:
                print(" Respuesta no válida. El Monte te atrapa. FIN DEL JUEGO. 🌿\n")
        elif decision2 == "sur":
            print("\n⬇️ Vuelves atrás, pero te arrepientes y decides intentarlo de nuevo.\n")
            print("🔄 Regresas al inicio.\n")
            start_game()  # Reinicia el juego
        else:
            print(" Respuesta no válida. Te pierdes en la entrada. FIN DEL JUEGO. 🕳️💀\n")
    elif decision1 == "cuchillo":
        # --- NIVEL 2 (Ruta del Cuchillo) ---
        print("\n🗡️ Sacas el cuchillo. Avanzas con Cuidado en la selva.\n")
        print("🌿 Escuchas sonidos de animales cercanos.\n")

        decision2 = input("¿Decides AVANZAR 🏃‍♂️, ESPERAR o DEFENDERTE ? > ").lower()

        if decision2 == "avanzar":
            print("\n Avanzas y encuentras un grupo de traficantes.\n")
            print(" Te ofrecen unirse o te amenazan.\n")

            decision3 = input("¿Qué eliges? ¿ÚNETE, NIEGA o ATACA 🗡️? > ").lower()

            if decision3 == "unete":
                print("\n Te unes, pero te traicionan.\n")
                print("☠️ FIN DEL JUEGO. La confianza ciega es mortal. 💀️\n")
            elif decision3 == "niega":
                print("\n Niega y huyes, pero te persiguen.\n")
                print("  FIN DEL JUEGO. No puedes escapar. 💀️\n")
            elif decision3 == "ataca":
                print("\n🗡️ Atacas y derrotas a algunos, pero llegan más.\n")
                print("☠️ FIN DEL JUEGO. Eres superado. ☠️\n")
            else:
                print("😵 Respuesta no válida. Los traficantes te capturan. FIN DEL JUEGO. 🕵️‍♂️💀\n")
        elif decision2 == "esperar":
            print("\n Esperas y los animales pasan de largo.\n")
            print("🐒 Ves monos que te guían a un río.\n")

            decision3 = input("¿SIGUES a los monos , IGNORAS o CRUZAS solo ? > ").lower()

            if decision3 == "sigues":
                print("\n 🐒 Los monos te llevan a un lugar seguro.\n")
                print("🇺🇸 ¡HAS LLEGADO A LOS ESTADOS UNIDOS! 🎉🏆\n")
            elif decision3 == "ignoras":
                print("\n🚶‍♂️ Ignoras y te pierdes.\n")
                print("☠️ FIN DEL JUEGO. Sin guía, fallas. ☠️\n")
            elif decision3 == "cruzas":
                print("\n🏊️ Cruzas solo y te ahogas.\n")
                print("☠️ FIN DEL JUEGO. El río es peligroso. ☠️\n")
            else:
                print(" Respuesta no válida. Los monos te abandonan. FIN DEL JUEGO. 🐒\n")
        elif decision2 == "defiendes":
               print("\n  Te defiendes de un animal, pero atraes más.\n")

               print(" Respuesta no válida. Los animales te atacan. FIN DEL JUEGO. 🌿💀\n")
        else:
               print(" Respuesta no válida. Caes al suelo y decides que no es para ti. FIN DEL JUEGO. 🕳️\n")

# Iniciar el programa
if __name__ == "__main__":
    start_game()
