from pyscript import display, document


def general_weighted_average(e):
    document.getElementById('student_info').innerHTML = ""
    document.getElementById('summary').innerHTML = ""
    document.getElementById('output').innerHTML = ""
    subjects = ['Science', 'Math', 'English', 'Filipino', 'ICT', 'PE']

    science_unit = 5
    math_unit = 5
    english_unit = 5
    filipino_unit = 3
    ict_unit = 2
    pe_unit = 1

    first_name = document.getElementById('first_name').value
    last_name = document.getElementById('last_name').value
    science = float(document.getElementById('science').value)
    math = float(document.getElementById('math').value)
    english = float(document.getElementById('english').value)
    filipino = float(document.getElementById('filipino').value)
    ict = float(document.getElementById('ict').value)
    pe = float(document.getElementById('pe').value)

    weighted_sum = (
        science * science_unit +
        math * math_unit +
        english * english_unit +
        filipino * filipino_unit +
        ict * ict_unit +
        pe * pe_unit
    )

    total_units = (
        science_unit +
        math_unit +
        english_unit +
        filipino_unit +
        ict_unit +
        pe_unit
    )

    gwa = weighted_sum / total_units
    summary = f"""Science: {science:.0f}
Math: {math:.0f}
English: {english:.0f}
Filipino: {filipino:.0f}
ICT: {ict:.0f}
PE: {pe:.0f}
"""

    display(f"Name: {first_name} {last_name}", target="student_info")
    display(summary, target="summary")
    display(f"Your general weighted average is {gwa:.2f}", target="output")    

    <script type="py" src="main2.py"></script>