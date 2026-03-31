
gp = {
    "Province": "Gauteng",
    "Capital": "Johannesburg",
    "Population": "16,100,000",
    "Area (km²)": "18,178",
    "Main Languages": ["Zulu", "English", "Afrikaans"]
}

wc = {
    "Province": "Western Cape",
    "Capital": "Cape Town",
    "Population": "7,400,000",
    "Area (km²)": "129,449",
    "Main Languages": ["Afrikaans", "English", "Xhosa"]
}

kzn = {
    "Province": "KwaZulu-Natal",
    "Capital": "Pietermaritzburg",
    "Population": "11,500,000",
    "Area (km²)": "94,361",
    "Main Languages": ["Zulu", "English"]
}

ec = {
    "Province": "Eastern Cape",
    "Capital": "Bhisho",
    "Population": "6,700,000",
    "Area (km²)": "168,966",
    "Main Languages": ["Xhosa", "Afrikaans", "English"]
}

fs = {
    "Province": "Free State",
    "Capital": "Bloemfontein",
    "Population": "2,900,000",
    "Area (km²)": "129,825",
    "Main Languages": ["Sesotho", "Afrikaans"]
}

lp = {
    "Province": "Limpopo",
    "Capital": "Polokwane",
    "Population": "5,900,000",
    "Area (km²)": "125,754",
    "Main Languages": ["Sepedi", "Tsonga", "Venda"]
}

mp = {
    "Province": "Mpumalanga",
    "Capital": "Mbombela",
    "Population":"4,700,000",
    "Area (km²)": "76,495",
    "Main Languages": ["Swazi", "Zulu", "Ndebele"]
}

nw = {
    "Province": "North West",
    "Capital": "Mahikeng",
    "Population": "4,100,000",
    "Area (km²)": "104,882",
    "Main Languages": ["Setswana", "Afrikaans"]
}

nc = {
    "Province": "Northern Cape",
    "Capital": "Kimberley",
    "Population": "1,300,000",
    "Area (km²)": "372,889",
    "Main Languages": ["Afrikaans", "Setswana"]
}

print("=== SA Data Explorer ===")
print("GP (Gauteng), WC (Western Cape), KZN (KwaZulu-Natal), EC (Eastern Cape), FS (Free State), LP (Limpopo), MP (Mpumalanga), NC (Northern Cape), NW (North West)")
print("Type quit to exit the program.")
print()

while True:
    province = input("Enter the code of the province you would like to explore?: ").lower().strip()
    print()

    if province == "gp" :
        print(f"========== {gp.get("Province").title()} ==========")
        for key, value in gp.items():
            print(f"{key:<20} {value}")

    elif province == "wc" :
        print(f"========== {wc.get("Province").title()} ==========")
        for key, value in wc.items():
            print(f"{key:<20} {value}")

    elif province == "kzn" :
        print(f"========== {kzn.get("Province").title()} ==========")
        for key, value in kzn.items():
            print(f"{key:<20} {value}")

    elif province == "ec" :
        print(f"========== {ec.get("Province").title()} ==========")
        for key, value in ec.items():
            print(f"{key:<20} {value}")

    elif province == "fs" :
        print(f"========== {fs.get("Province").title()} ==========")
        for key, value in fs.items():
            print(f"{key:<20} {value}")

    elif province == "lp" :
        print(f"========== {lp.get("Province").title()} ==========")
        for key, value in lp.items():
            print(f"{key:<20} {value}")

    elif province == "mp" :
        print(f"========== {mp.get("Province").title()} ==========")
        for key, value in mp.items():
            print(f"{key:<20} {value}")

    elif province == "nw" :
        print(f"========== {nw.get("Province").title()} ==========")
        for key, value in nw.items():
            print(f"{key:<20} {value}")

    elif province == "nc" :
        print(f"========== {nc.get("Province").title()} ==========")
        for key, value in nc.items():
            print(f"{key:<20} {value}")

    elif province == "quit":
        print("Exiting the program. Goodbye!")
        break

    else:
        print("The province that was given is incorrect please make sure it is a valid province or check the spelling.")

    print()
    print("="*40)