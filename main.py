from pyscript import document

def AvTwo(event):

    num1=float(document.getElementById("num1").value)
    num2=float(document.getElementById("num2").value)

    result= (num1+num2) / 2

    document.getElementById("result").innerText = "Average: " +str(result)
    if result >= 75:
            document.getElementById("passed").innerText = "✅ Passed"
    else:
            document.getElementById("passed").innerText = "❌ Failed"