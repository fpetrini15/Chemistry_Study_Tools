from random import shuffle

ion_name_dict = {
    "ammonium": [["+", "1+", "+1"], "NH4"],
    "nitrite": [["-", "1-", "-1"], "NO2"],
    "nitrate": [["-", "1-", "-1"], "NO3"],
    "sulfite": [["2-", "-2"], "SO3"],
    "sulfate": [["2-", "-2"], "SO4"],
    "hydroxide": [["-", "1-", "-1"], "OH"],
    "cyanide": [["-", "1-", "-1"], "CN"],
    "phosphate": [["3-", "-3"], "PO4"],
    "carbonate": [["2-", "-2"], "CO3"],
    "hypochlorite": [["-", "1-", "-1"], "ClO"],
    "chlorite": [["-", "1-", "-1"], "ClO2"],
    "chlorate": [["-", "1-", "-1"], "ClO3"],
    "perchlorate": [["-", "1-", "-1"], "ClO4"],
    "acetate": [["-", "1-", "-1"], "C2H3O2"],
    "permanganate": [["-", "1-", "-1"], "MnO4"],
    "dichromate": [["2-", "-2"], "Cr2O7"],
    "chromate": [["2-", "-2"], "CrO4"],
    "peroxide": [["2-", "-2"], "O2"],
}
chemical_formula_dict = {
    "NH4": [["+", "1+", "+1"], "ammonium"],
    "NO2": [["-", "1-", "-1"], "nitrite"],
    "NO3": [["-", "1-", "-1"], "nitrate"],
    "SO3": [["2-", "-2"], "sulfite"],
    "SO4": [["2-", "-2"], "sulfate"],
    "OH": [["-", "1-", "-1"], "hydroxide"],
    "CN": [["-", "1-", "-1"], "cyanide"],
    "PO4": [["3-", "-3"], "phosphate"],
    "CO3": [["2-", "-2"], "carbonate"],
    "ClO": [["-", "1-", "-1"], "hypochlorite"],
    "ClO2": [["-", "1-", "-1"], "chlorite"],
    "ClO3": [["-", "1-", "-1"], "chlorate"],
    "ClO4": [["-", "1-", "-1"], "perchlorate"],
    "C2H3O2": [["-", "1-", "-1"], "acetate"],
    "MnO4": [["-", "1-", "-1"], "permanganate"],
    "Cr2O7": [["2-", "-2"], "dichromate"],
    "CrO4": [["2-", "-2"], "chromate"],
    "O2": [["2-", "-2"], "peroxide"],
}

CHARGE_LIST_INDEX = 0
ION_NAME_INDEX = CHEM_FORMULA_INDEX = 1


def test_names_to_chemical_formulas():
    ion_names = list(ion_name_dict.keys())
    shuffle(ion_names)  # randomize
    total_questions = len(ion_names)
    correct_answers = 0
    for name in ion_names:
        usr_chemical_formula = input(
            "Please provide the chemical formula for {}: ".format(name)
        )
        if usr_chemical_formula == ion_name_dict[name][CHEM_FORMULA_INDEX]:
            correct_answers += 1
        else:
            print(
                "Incorrect. Correct answer is {}".format(
                    ion_name_dict[name][CHEM_FORMULA_INDEX]
                )
            )
    print(
        "You got {} / {} correct or {}%".format(
            correct_answers,
            total_questions,
            float(correct_answers / total_questions) * 100,
        )
    )
    return


def test_chemical_formulas_to_names():
    chemical_formulas = list(chemical_formula_dict.keys())
    shuffle(chemical_formulas)  # randomize
    total_questions = len(chemical_formulas)
    correct_answers = 0
    for chemical_formula in chemical_formulas:
        usr_ion_name = input(
            "Please provide the chemical formula for {}: ".format(chemical_formula)
        )
        if (
            usr_ion_name.lower()
            == chemical_formula_dict[chemical_formula][ION_NAME_INDEX]
        ):
            correct_answers += 1
        else:
            print(
                "Incorrect. Correct answer is {}".format(
                    chemical_formula_dict[chemical_formula][ION_NAME_INDEX]
                )
            )
    print(
        "You got {} / {} correct or {}%".format(
            correct_answers,
            total_questions,
            float(correct_answers / total_questions) * 100,
        )
    )
    return


def test_names_to_ion_charges():
    ion_names = list(ion_name_dict.keys())
    shuffle(ion_names)  # randomize
    total_questions = len(ion_names)
    correct_answers = 0
    for name in ion_names:
        usr_ion_charge = input("Please provide the ionic charge for {}: ".format(name))
        match_found = 0
        for charge in ion_name_dict[name][
            CHARGE_LIST_INDEX
        ]:  # multiple formats for charge (e.g., - , 1-, -1)
            if usr_ion_charge == charge:
                correct_answers += 1
                match_found = 1
                break
        if not match_found:
            print(
                "Incorrect. One of the following is accepted as correct {}".format(
                    ion_name_dict[name][CHARGE_LIST_INDEX]
                )
            )
    print(
        "You got {} / {} correct or {}%".format(
            correct_answers,
            total_questions,
            float(correct_answers / total_questions) * 100,
        )
    )
    return


def test_chemical_formulas_to_ion_charges():
    chemical_formulas = list(chemical_formula_dict.keys())
    shuffle(chemical_formulas)  # randomize
    total_questions = len(chemical_formulas)
    correct_answers = 0
    for chemical_formula in chemical_formulas:
        usr_ion_charge = input(
            "Please provide the ionic charge for {}: ".format(chemical_formula)
        )
        match_found = 0
        for charge in chemical_formula_dict[chemical_formula][
            CHARGE_LIST_INDEX
        ]:  # multiple formats for charge (e.g., - , 1-, -1)
            if usr_ion_charge == charge:
                correct_answers += 1
                match_found = 1
                break
        if not match_found:
            print(
                "Incorrect. One of the following is accepted as correct {}".format(
                    chemical_formula_dict[chemical_formula][CHARGE_LIST_INDEX]
                )
            )
    print(
        "You got {} / {} correct or {}%".format(
            correct_answers,
            total_questions,
            float(correct_answers / total_questions) * 100,
        )
    )
    return


def switch(selection):
    match selection:
        case "1":
            test_names_to_chemical_formulas()
        case "2":
            test_chemical_formulas_to_names()
        case "3":
            test_names_to_ion_charges()
        case "4":
            test_chemical_formulas_to_ion_charges()
        case _:
            print("Invalid selection provided")
            return 1


if __name__ == "__main__":
    print("Welcome to the polyatomic ion quiz!")
    print("Please select an aspect to quiz based on the following:")
    print("Select 1 to be quizzed on chemical formulas based on the name.")
    print("Select 2 to be quizzed on names based on the chemical formulas.")
    print("Select 3 to be quizzed on ion charge based on the name.")
    print("Select 4 to be quizzed on ion charge based on the chemical formulas.")

    selection = input("Please enter your selection: ")
    switch(selection)
