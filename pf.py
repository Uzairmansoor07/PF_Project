import streamlit as st

# Functions
def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

# Title
st.title("Simple Calculator")

# Inputs
num1 = st.number_input("Enter First Number")
num2 = st.number_input("Enter Second Number")

# Operation
op = st.selectbox("Choose Operation", ["Add", "Subtract", "Multiply", "Divide"])

# Button
if st.button("Calculate"):
    if op == "Add":
        result = add(num1, num2)
    elif op == "Subtract":
        result = sub(num1, num2)
    elif op == "Multiply":
        result = mul(num1, num2)
    elif op == "Divide":
        result = div(num1, num2)

    st.success(f"Result: {result}")
