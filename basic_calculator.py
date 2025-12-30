import streamlit as st
st.title('BASIC CALCULATOR')
num1 = st.number_input('Enter Your 1st Number')
num2 =  st.number_input('Enter Your 2nd Number')
operation = st.selectbox("Select Operation",['+','-','*','/'])
result = None
if st.button('Calculate'):
    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        if num2 == 0:
            st.error('Error! Division by Zero')
            result = None
        else:
            result = num1 / num2
    else:
        st.error('Invalid Operation Selected')
        result = None
if result != None:
    st.success(f'Answer: {result}')