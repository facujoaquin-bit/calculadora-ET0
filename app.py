import streamlit as st
import math

st.set_page_config(page_title="Calculadora ET0", page_icon="🌱")

st.title("🌱 Calculadora de ET₀")
st.write("Método Penman-Monteith (FAO-56)")

# Cajas para ingresar los datos desde el celular
col1, col2 = st.columns(2)

with col1:
    Tmax = st.number_input("Temp. Máxima (°C)", value=25.0, step=0.1)
    Tmin = st.number_input("Temp. Mínima (°C)", value=12.0, step=0.1)
    Tmed = st.number_input("Temp. Media (°C)", value=18.5, step=0.1)
    VelVient = st.number_input("Vel. Viento (m/s)", value=2.0, step=0.1)
    HRmed = st.number_input("Humedad Relativa (%)", value=60.0, step=1.0)

with col2:
    Helio = st.number_input("Heliofanía (horas)", value=8.0, step=0.1)
    MSNM = st.number_input("Altitud (MSNM)", value=750.0, step=10.0)
    N = st.number_input("Horas máximas de sol (N)", value=12.0, step=0.1)
    Ra = st.number_input("Radiación extraterrestre (Ra)", value=35.0, step=0.1)

# Botón grande para calcular
if st.button("Calcular ET₀", type="primary", use_container_width=True):
    if N <= 0 or Ra <= 0:
        st.error("Los valores de N y Ra deben ser mayores a 0.")
    else:
        ET0 = (0.408*((4098*(0.6108*math.exp((17.27*Tmed)/(Tmed+237.33))))/((Tmed+237.3)**2))*(0.77*(0.25+0.5*(Helio/N))*Ra-(4.903*10**-9*(((Tmax+273.16)**4+(Tmin+273.16)**4)/2)*(0.34-0.14*math.sqrt(((0.6108*math.exp((17.27*Tmax)/(Tmax+237.3)))+(0.6108*math.exp((17.27*Tmin)/(Tmin+237.3))))/2*(HRmed/100)))*(1.35*(((0.25+0.5*Helio/N)*Ra)/((0.75+2*10**-5*MSNM)*Ra))-0.35)))+(6.65*10**-4*(101.3*(((293-6.5*10**-3*MSNM)/293)**5.26)))*(900/(Tmed+273))*(VelVient*(4.87/(math.log(67.8*10-5.42))))*(((0.6108*math.exp((17.27*Tmax)/(Tmax+237.3)))+(0.6108*math.exp((17.27*Tmin)/(Tmin+237.3))))/2-((0.6108*math.exp((17.27*Tmax)/(Tmax+237.3)))+(0.6108*math.exp((17.27*Tmin)/(Tmin+237.3))))/2*(HRmed/100)))/(((4098*(0.6108*math.exp((17.27*Tmed)/(Tmed+237.33))))/((Tmed+237.3)**2))+(6.65*10**-4*(101.3*(((293-6.5*10**-3*MSNM)/293)**5.26)))*(1+0.34*(VelVient*(4.87/(math.log(67.8*10-5.42))))))
        
        st.success(f"### Resultado: {ET0:.2f} mm/día")
