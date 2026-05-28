import pandas as pd
import streamlit as st
import plotly.express as px 

# cargar data set
df=px.data.gapminder()

st.header("Data Visualization with streamlit and plotly")
st.subheader("Ejercicio para la cohort 64 de Tripleten")

#añadimos selectbox de streamlit para continentes
options = df["continent"].unique()

selection= st.segmented_control("Select Continents", options, selection_mode="multi", default=options)

st.markdown(f"Your selected options: {selection}.")

#segundo selector por paises

options = st.multiselect("Select countries",df["country"].unique(),max_selections=5,default=df["country"].unique()[:5],)

st.write("You selected:", options)

filtered_df=df[df["continent"].isin(selection) & (df["country"].isin(options))]

visual= px.scatter(
    filtered_df,
    x="gdpPercap",
    y="lifeExp",
    size="pop",
    color="continent",
    hover_name="country"
)

st.plotly_chart(visual)

st.dataframe(filtered_df) #este elemento inserta el DF en mi app