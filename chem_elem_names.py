import random
elements = [
    ["Al", "Aluminum"],
    ["Ar", "Argon"],
    ["Ba", "Barium"],
    ["Be", "Beryllium"],
    ["Bi", "Bismuth"],
    ["B", "Boron"],
    ["Br", "Bromine"],
    ["Cd", "Cadmium"],
    ["Ca", "Calcium"],
    ["C", "Carbon"],
    ["Cs", "Cesium"],
    ["Cl", "Chlorine"],
    ["Cr", "Chromium"],
    ["Co", "Cobalt"],
    ["Cu", "Copper"],
    ["F", "Fluorine"],
    ["Fr", "Francium"],
    ["Ga", "Gallium"],
    ["Au", "Gold"],
    ["He", "Helium"],
    ["H", "Hydrogen"],
    ["I", "Iodine"],
    ["Fe", "Iron"],
    ["Kr", "Krypton"],
    ["Pb", "Lead"],
    ["Li", "Lithium"],
    ["Mg", "Magnesium"],
    ["Mn", "Manganese"],
    ["Hg", "Mercury"],
    ["Mo", "Molybdenum"],
    ["Ne", "Neon"],
    ["Ni", "Nickel"],
    ["N", "Nitrogen"],
    ["O", "Oxygen"],
    ["Pd", "Palladium"],
    ["P", "Phosphorus"],
    ["Pt", "Platinum"],
    ["Pu", "Plutonium"],
    ["K", "Potassium"],
    ["Ra", "Radium"],
    ["Rn", "Radon"],
    ["Sc", "Scandium"],
    ["Se", "Selenium"],
    ["Si", "Silicon"],
    ["Ag", "Silver"],
    ["Na", "Sodium"],
    ["Sr", "Strontium"],
    ["S", "Sulfur"],
    ["Sn", "Tin"],
    ["Ti", "Titanium"],
    ["W", "Tungsten"],
    ["U", "Uranium"],
    ["V", "Vanadium"],
    ["Xe", "Xenon"],
    ["Y", "Yttrium"],
    ["Zn", "Zinc"],
    ["Zr", "Zirconium"]
]


def shuffleList(lst):
    lst_to_shuffle = lst[:]
    random.shuffle(lst_to_shuffle)
    return lst_to_shuffle

def main():

    bin_flag = 0
    
    shuffleList(elements)
    bin_choice = int(input("U wanna do name to symbol (0) or symbol to name (1): "))

    while bin_choice not in [0,1]:
        print("input valid number")
        bin_choice = input("U wanna do name to symbol (0) or symbol to name (1): ")

    if not bin_choice:
        bin_flag = not bin_flag
    
    for elem in elements:
        answer = input(f"{elem[bin_flag]}: ")
        while answer not in [elem[not(bin_flag)],elem[not(bin_flag)].lower()]:
            print(elem[not(bin_flag)].lower())
            print("Wrong name, try again.")
            answer = input(f"{bin_flag}: ")

    print('U did them all!')
    print('Now lets switch')
    


    
main()
