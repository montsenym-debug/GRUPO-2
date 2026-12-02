"""MatIA · Funciones para depurar texto y códigos. Retos 2 y 4."""

TILDES = {"Á": "A", "É": "E", "Í": "I", "Ó": "O", "Ú": "U", "Ü": "U"}


def normalizar_codigo(texto):
    """' bn022r ' -> 'BN022R' ; '8393184.0' -> '8393184' ; '' -> ''."""
    codigo = str(texto).strip().upper()               # quita espacios y pasa a mayúsculas
    if codigo.endswith(".0") and codigo[:-2].isdigit():
        codigo = codigo[:-2]                          # 8393184.0 -> 8393184
    return codigo


def normalizar_texto(texto):
    """' Mosquito  curvo ' -> 'MOSQUITO CURVO': mayúsculas, sin tildes, sin espacios sobrantes."""
    resultado = ""
    for letra in str(texto).strip().upper():
        resultado += TILDES.get(letra, letra)         # si tiene tilde, la cambia; si no, la deja igual
    while "  " in resultado:
        resultado = resultado.replace("  ", " ")      # dos espacios seguidos -> uno
    return resultado


def es_codigo_fabricante(codigo):
    """True si el código (ya normalizado) tiene la forma habitual: 2 letras, 3 cifras, 1 letra y
    quizá 1 cifra al final. 'BN022R' -> True ; '8393184' -> False ; 'CONMED' -> False."""
    if len(codigo) not in (6, 7):
        return False
    forma_ok = codigo[0:2].isalpha() and codigo[2:5].isdigit() and codigo[5].isalpha()
    if len(codigo) == 7:
        forma_ok = forma_ok and codigo[6].isdigit()   # cifra opcional al final (EA831R5)
    return forma_ok


def codigo_de_nombre(nombre):
    """'0b181205-NB114R_18_JPG.rf.XYZ' -> 'NB114R'. Formato: hash-CODIGO_indice_...  ('' si no encaja)."""
    # TODO: Reto 4. Mismo código que el martes: split('-', 1) y split('_', 1).
    # Devolved el código ya normalizado con normalizar_codigo.
    return ""


def pruebas_reto2():
    assert normalizar_codigo(" bn022r ") == "BN022R"
    assert normalizar_codigo("8393184.0") == "8393184"
    assert normalizar_codigo("") == ""
    assert normalizar_texto(" Mosquito  curvo ") == "MOSQUITO CURVO"
    assert normalizar_texto("Disección") == "DISECCION"
    assert normalizar_texto("") == ""
    assert es_codigo_fabricante("BN022R") and es_codigo_fabricante("EA831R5")
    assert not es_codigo_fabricante("8393184") and not es_codigo_fabricante("CONMED") and not es_codigo_fabricante("")


def pruebas_reto4():
    assert codigo_de_nombre("0b181205-NB114R_18_JPG.rf.XYZ") == "NB114R"
    assert codigo_de_nombre("CAJA_cirugiaGeneralA_s3_01") == ""
    assert codigo_de_nombre("abc-SINGUIONBAJO") == ""
