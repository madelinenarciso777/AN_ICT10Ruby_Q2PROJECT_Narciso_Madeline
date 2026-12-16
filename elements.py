from pyscript import document

non_metals = {
    "H": {"name": "Hydrogen", "number": 1, "mass": 1.008},
    "He": {"name": "Helium", "number": 2, "mass": 4.0026},
    "C": {"name": "Carbon", "number": 6, "mass": 12.011},
    "N": {"name": "Nitrogen", "number": 7, "mass": 14.007},
    "O": {"name": "Oxygen", "number": 8, "mass": 15.999},
    "F": {"name": "Fluorine", "number": 9, "mass": 18.998},
    "Ne": {"name": "Neon", "number": 10, "mass": 20.180},
    "P": {"name": "Phosphorus", "number": 15, "mass": 30.974},
    "S": {"name": "Sulfur", "number": 16, "mass": 32.06},
    "Cl": {"name": "Chlorine", "number": 17, "mass": 35.45},
    "Ar": {"name": "Argon", "number": 18, "mass": 39.948},
    "Se": {"name": "Selenium", "number": 34, "mass": 78.971},
    "Br": {"name": "Bromine", "number": 35, "mass": 79.904},
    "Kr": {"name": "Krypton", "number": 36, "mass": 83.798},
    "I": {"name": "Iodine", "number": 53, "mass": 126.90},
    "Xe": {"name": "Xenon", "number": 54, "mass": 131.29},
    "At": {"name": "Astatine", "number": 85, "mass": 210},
    "Rn": {"name": "Radon", "number": 86, "mass": 222},
    "Ts": {"name": "Tennessine", "number": 117, "mass": 294},
    "Og": {"name": "Oganesson", "number": 118, "mass": 294},
}


def check_element(event):
    raw_symbol = document.getElementById("element_input").value.strip()
    output = document.getElementById("element_output")
    symbol = raw_symbol.capitalize()

    if symbol in non_metals:
        info = non_metals[symbol]
        output.innerHTML = (
            f"<strong>Symbol:</strong> {symbol}<br>"
            f"<strong>Element:</strong> {info['name']}<br>"
            f"<strong>Atomic Number:</strong> {info['number']}<br>"
            f"<strong>Atomic Mass:</strong> {info['mass']}"
        )
    else:
        output.innerHTML = (
            f"<span class='text-danger fw-semibold'>"
            f"'{raw_symbol}' does not exist in the non-metals list."
            f"</span>"
        )