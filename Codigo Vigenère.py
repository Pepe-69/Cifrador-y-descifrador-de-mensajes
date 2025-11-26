print("¡Hola Usuario! Bienvenido al cifrador en código Vigenère.")
elec=int(input("Escriba 1 para cifrar, 2 para descifrar y 3 para parar: "))
mapa={
    "a": 26, "A": 54, "b": 2, "B": 52, "c": 8, "C": 50, "d": 13, "D": 48,
    "e": 4, "E": 46, "f": 6, "F": 44, "g": 19," G": 42, "h": 22, "H": 40,
    "i": 16, "I": 38, "j": 23, "J": 36, "k": 1, "K": 34, "l": 18, "L": 32,
    "m": 10, "M": 30, "n": 9, "N": 28, "ñ":  24,"Ñ": 53, "o": 5, "O": 51,
    "p": 12, "P": 49, "q": 25, "Q": 47, "r": 3, "R": 45, "s": 15, "S": 43, 
    "t": 0, "T": 41, "u": 17, "U": 39, "v": 7, "V": 37, "w": 14, "W": 35,
    "x": 21, "X": 33, "y": 11, "Y": 31, "z": 20, "Z": 29, " ": 27, ",": 55,
    ".": 56, ";": 57, ":": 58, "¡": 59, "!": 60, "¿": 61, "?": 62, "(": 63,
    ")": 64, "[": 65, "]": 66, "{": 67, "}": 68, "@": 69
    }
while elec==1 or elec==2 or elec!=3:
    if elec==1:
        Palclave=input("Introduzca la clave: ")
        Palabra=input("Escriba la palabra o mensaje: ")
        PalClave_Expandida=(Palclave*((len(Palabra)//len(Palclave)) + 1))[:len(Palabra)]
        Cifrado_Numérico = []
        for p, c in zip(Palabra, PalClave_Expandida):
            valor_p = mapa[p]
            valor_c = mapa[c]
            suma=(valor_p + valor_c) % 70
            Cifrado_Numérico.append(suma)
        mapa_inverso = {v: k for k, v in mapa.items()}
        Cifrado_Letras = [mapa_inverso[num] for num in Cifrado_Numérico]
        resultado = "".join(Cifrado_Letras)
        print("Mensaje cifrado: ", resultado)
        elec=int(input("Escriba 1 para cifrar, 2 para descifrar y 3 para parar: "))
        
    elif elec==2:
        Palclave=input("Introduzca la clave: ")
        Palabracif=input("Escriba la palabra o mensaje que quieres descifrar: ")
        PalClave_Expandida=(Palclave*((len(Palabracif)//len(Palclave)) + 1))[:len(Palabracif)]
        mapa_inverso = {v: k for k, v in mapa.items()}
        Descifrado_Numérico = []
        for p_cif, c in zip(Palabracif, PalClave_Expandida):
            valor_p_cif = mapa[p_cif]
            valor_c = mapa[c]
            resta=(valor_p_cif - valor_c) % 70
            
            Descifrado_Numérico.append(resta)
        Descifrado_Letras = [mapa_inverso[num] for num in Descifrado_Numérico]
        resultado2 = "".join(Descifrado_Letras)
        print("Mensaje descifrado: ", resultado2)
            
        elec=int(input("Escriba 1 para cifrar, 2 para descifrar y 3 para parar: "))
    else:
        print("Ese número no es válido")
        elec=int(input("Escriba 1 para cifrar, 2 para descifrar y 3 para parar: "))


