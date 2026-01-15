#conditional statements 
from pyscript import display, document


def temp_conversion(e):
    document.getElementById('output').innerHTML = ' '  # will clear the output

    F = float(document.getElementById("temp").value)
    temp = (F - 32) * 5/9
    display(f'Converted temperature is {temp}', target="output")
 

    if temp >37.8 :  # will check if the remainder is zero
        display(f'Current temperature indicates a fever', target='output')
    else:
        display(f'Current temperature is within normal range', target='output')
