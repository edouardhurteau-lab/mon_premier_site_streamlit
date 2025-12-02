import streamlit as st
import pandas as pd

# st.write("Choisis ton quartier")
# Titre principal de l'application (affiché en haut de la page)
st.title("Bienvenue sur le site web de Ede")

ville = st.selectbox("Quelle est ta destination?", 
            ['Bronx', 'Brooklyn', 'Queens', 'Manhattan']) 
st.write('___')

st.header(f"Tu as choisis {ville}")

# URLs d'images directes
if ville == 'Queens':
    url = "https://upload.wikimedia.org/wikipedia/commons/f/f8/Unisphere-2_%2827835155267%29.jpg"
    st.image(url, caption="Unisphére", use_container_width=True)
elif ville == 'Brooklyn':
    url = "https://upload.wikimedia.org/wikipedia/commons/b/bf/Soldiers_and_Sailors_Arch.jpg"
    st.image(url, caption="Arche commémorative des soldats et des marins", use_container_width=True)
elif ville == 'Bronx':
    url = "bronx.jpg"
    st.image(url, caption="Une rue, une histoire", use_container_width=True)
elif ville == 'Manhattan':
    url = "manhatan.jpg"
    st.image(url, caption="La tombe de la libertée", use_container_width=True)

#st.subheader("A Secondary Header")

# Affiche une ligne de texte simple (sans mise en forme particulière)
#st.text("My classic text")

# Affiche du texte avec mise en forme Markdown
#st.markdown(''':rainbow: :rainbow[My markdown]''')  # Ici, un effet arc-en-ciel est appliqué

# Affiche un dataframe (st.write accepte plusieurs arguments et plusieurs types de données)
#st.write(
#    pd.DataFrame({
#            "Cards": ['Name 1', 'Name 2', 'Name 3', 'Name 4'],
#            "Quantity": [0, 1, 0, 3]}
#    )
#)
