
print("=== SA Data Explorer ===")
print("Provinces: Gauteng, Western Cape, KwaZulu-Natal, Eastern Cape, Free State, Limpopo, Mpumalanga, North West, Northern Cape")
print()

province = input("Which province would you like to explore?: ").lower().strip()
print()

if province == "gauteng" :
    print(f"========== {province.title()} ==========")
    print(f"Capital:         {"Johannesburg":<15}")
    print(f"Population:      {"16,100,000":<15}")
    print(f"Area (km²):      {"18,178":<15}")
    print(f"Main Languages:  {"Zulu, English, Afrikaans":<15}")

elif province == "western cape" :
    print(f"========== {province.title()} ==========")
    print(f"Capital:         {"Cape Town":<15}")
    print(f"Population:      {"7,400,000":<15}")
    print(f"Area (km²):      {"129,449":<15}")
    print(f"Main Languages:  {"Afrikaans, English, Xhosa":<15}")

elif province == "kwaZulu-natal" :
    print(f"========== {province.title()} ==========")
    print(f"Capital:         {"Pietermaritzburg":<15}")
    print(f"Population:      {"11,500,000":<15}")
    print(f"Area (km²):      {"94,361":<15}")
    print(f"Main Languages:  {"Zulu, English":<15}")

elif province == "eastern cape" :
    print(f"========== {province.title()} ==========")
    print(f"Capital:         {"Bhisho":<15}")
    print(f"Population:      {"6,700,000":<15}")
    print(f"Area (km²):      {"168,966":<15}")
    print(f"Main Languages:  {"Xhosa, Afrikaans, English":<15}")

elif province == "free state" :
    print(f"========== {province.title()} ==========")
    print(f"Capital:         {"Bloemfontein":<15}")
    print(f"Population:      {"2,900,000":<15}")
    print(f"Area (km²):      {"129,825":<15}")
    print(f"Main Languages:  {"Sesotho, Afrikaans":<15}")

elif province == "limpopo" :
    print(f"========== {province.title()} ==========")
    print(f"Capital:         {"Polokwane":<15}")
    print(f"Population:      {"5,900,000":<15}")
    print(f"Area (km²):      {"125,754":<15}")
    print(f"Main Languages:  {"Sepedi, Tsonga, Venda":<15}")

elif province == "mpumalanga" :
    print(f"========== {province.title()} ==========")
    print(f"Capital:         {"Mbombela":<15}")
    print(f"Population:      {"4,700,000":<15}")
    print(f"Area (km²):      {"76,495":<15}")
    print(f"Main Languages:  {"Swazi, Zulu, Ndebele":<15}")

elif province == "north west" :
    print(f"========== {province.title()} ==========")
    print(f"Capital:         {"Mahikeng":<15}")
    print(f"Population:      {"4,100,000":<15}")
    print(f"Area (km²):      {"104,882":<15}")
    print(f"Main Languages:  {"Setswana, Afrikaans":<15}")

elif province == "northern cape" :
    print(f"========== {province.title()} ==========")
    print(f"Capital:         {"Kimberley":<15}")
    print(f"Population:      {"1,300,000":<15}")
    print(f"Area (km²):      {"372,889":<15}")
    print(f"Main Languages:  {"Afrikaans, Setswana":<15}")

else:
    print("The province that was given is incorrect please make sure it is a valid province or check the spelling.")

print()
print("="*40)
