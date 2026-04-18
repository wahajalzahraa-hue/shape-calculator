import streamlit as st 
st.header("Shape calculation") 
shape= st.selectbox("Chose a shape" , ["Circle","Rectangle"]) 

area=None
Perimeter =None

if shape == "Circle":
    Radius=st.number_input("Radius: ", min_value=0.0)
    area=Radius * Radius * 3.14
    Perimeter = 2 * 3.14 * Radius

if shape == "Rectangle" :
    width= st.number_input("width :",min_value=0)
    high= st.number_input("high :",min_value=0)
    area= width * high 
    Perimeter = 2 * (width + high)
btn=st.button("Calculate") 
if btn :
    st.write("Area is : " ,area)
    st.write("Perimeter is : " , Perimeter )