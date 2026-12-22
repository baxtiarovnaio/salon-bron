qizmetter = {"Shash ulgisi": 15, "Manikyur": 10, "Makiyaj": 20}

waqittar = ["10:00", "12:00", "14:00", "16:00"]
brondar = {}


def menyu_korsetiw():
    print("1. Qizmetter")
    print("2. Bos waqittar")
    print("3. Bronlaw")
    print("4. Brondarim")
    print("5. Shigiw")


def qizmetterdi_korsetiw():
    """Hár bir qizmettiń atin hám baǵasin dollarda shigaradi."""
    print("--- QIZMETTER ---")
    for qizmet, baǵa in qizmetter.items():
        print(f"{qizmet} - ${baǵa}")


def waqittardi_korsetiw():
    if len(waqittar) == 0:
        print("Bos waqit joq")
    else:
        print("--- BOS WAQITTAR ---")
        for waqit in waqittar:
            print(waqit)


def bronlaw():
    qizmet = input("Qizmet ati: ")
    if qizmet not in qizmetter:
        print("Bunday qizmet joq")
        return

    waqit = input("Waqit (misali 10:00): ")
    if waqit not in waqittar:
        print("Bul waqit bánt")
        return

    brondar[waqit] = qizmet
    waqittar.remove(waqit)
    print("Bronlandi!")


def brondardi_korsetiw():
    if len(brondar) == 0:
        print("Ali bron joq")
    else:
        print("--- BRONDARIM ---")
        for waqit, qizmet in brondar.items():
            baǵa = qizmetter[qizmet]
            print(f"{waqit} - {qizmet} (${baǵa})")


ameller = {
    "1": qizmetterdi_korsetiw,
    "2": waqittardi_korsetiw,
    "3": bronlaw,
    "4": brondardi_korsetiw,
}

while True:
    menyu_korsetiw()
    tańlaw = input("Tanla (1-5): ")

    if tańlaw == "5":
        print("Xosh bol")
        break
    elif tańlaw in ameller:
        ameller[tańlaw]()
