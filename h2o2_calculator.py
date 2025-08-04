import streamlit as st

st.title("H2O2 Solution Calculator")

# Input fields
concentration = st.number_input("Concentration [uM]:", min_value=0, value=0, step=1)
volume = st.number_input("Volume [ml]:", min_value=0, value=0, step=1)
h2o2_concentration = st.number_input("Concentration of H2O2 [%]:", min_value=0.0, value=0.0, step=0.1)

# Calculate and display results when all inputs are provided and concentration > 0
if concentration > 0 and volume > 0 and h2o2_concentration > 0:
    c_of_H2O2 = 9.79 * h2o2_concentration / 30
    H2O2 = concentration * volume / (1000 * c_of_H2O2)
    media = volume - H2O2 / 1000
    
    st.write(f"**H2O2:** {H2O2:.3f}ul + **Media:** {media:.3f}ml")

st.caption("created by davis_K")