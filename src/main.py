import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import re

my_array = np.array([1, 2, 3])
primary_to_clean = pd.read_csv("tables/dataset_primario.csv")
secondary_to_clean = pd.read_csv("tables/table_anno_winner_presenter.csv")


secondary = secondary_to_clean[["Anno", "Presentatore", "Partecipanti", "Vincitore"]] #cleaned table -only columns we might need
#cleaning position: using only valid positions: from 1 to 10th place
pattern = r"\d+"
primary_valid_positions = primary_to_clean[primary_to_clean["Posizione"].astype(str).str.match(pattern)]
primary_valid_positions = primary_valid_positions.drop(columns = ['Unnamed: 0']) #got rid of useless column and got only valid positions
primary_valid_positions
#turning valid positions into integer type positions:
# Rimuove il simbolo "º" e converte in intero
# primary_valid_positions['Posizione'].str.replace('º', '', regex=False).astype(int)  