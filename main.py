from pyscript import display, document

def collect_data(event=None):
    fullname = document.getElementById('fullname').value
    age = document.getElementById('age').value
    school_name = document.getElementById('school_name').value

    output_text = f"""Student Profile:<br>
    Name: {fullname}<br>
    Age: {age}<br>
    School: {school_name}"""
    document.getElementById('output').innerHTML = output_text

    output_text2 = f"Hi, {fullname}! You are {age} years old and you attend {school_name}."
    display(output_text2)
