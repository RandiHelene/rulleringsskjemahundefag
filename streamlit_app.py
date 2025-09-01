
import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

st.set_page_config(page_title="Rulleringsskjema for hundetrening", layout="wide")
st.title("🐾 Rulleringsskjema for hundetrening")

# Last inn Excel-filen
excel_data = pd.read_excel("Rulleringsskjema_hund.xlsx", sheet_name=None, engine="openpyxl")
parametre_df = excel_data["Parametre"]

# Hent parametre
starttid_raw = parametre_df.columns[1]
starttid_str = str(starttid_raw) if isinstance(starttid_raw, (int, float)) else starttid_raw
varighet = int(parametre_df.iloc[0, 1]) if pd.notna(parametre_df.iloc[0, 1]) else 15
antall_okter = int(parametre_df.iloc[1, 1]) if pd.notna(parametre_df.iloc[1, 1]) else 12

# Hent stasjoner
stasjoner = parametre_df.iloc[4:9].dropna().values.tolist()

# Hent par
par_data = parametre_df.iloc[10:17].dropna().values.tolist()
par_liste = [navn for _, navn in par_data]

# Hent hunder
hund_data = parametre_df.iloc[20:26].dropna().values.tolist()
hund_liste = [navn for _, navn in hund_data]

# Generer tidsspor
starttid = datetime.strptime(starttid_str, "%H:%M")
tidsspor = []
for i in range(antall_okter):
    start = starttid + timedelta(minutes=i * varighet)
    slutt = start + timedelta(minutes=varighet)
    tidsspor.append((i+1, start.strftime("%H:%M"), slutt.strftime("%H:%M")))

# Generer rulleringsplan
plan = []
for i in range(antall_okter):
    rad = [i+1, tidsspor[i][1], tidsspor[i][2]]
    for j in range(len(stasjoner)):
        par_index = (i + j) % len(par_liste)
        hund_index = (i + j) % len(hund_liste)
        rad.append(f"{par_liste[par_index]} + {hund_liste[hund_index]}")
    plan.append(rad)

# Lag DataFrame
kolonner = ["Økt", "Starttid", "Sluttid"] + [f"{instr} + {øvelse}" for instr, øvelse in stasjoner]
plan_df = pd.DataFrame(plan, columns=kolonner)

st.markdown("### 📋 Generert rulleringsplan")
st.dataframe(plan_df, use_container_width=True)
