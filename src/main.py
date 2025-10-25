import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import re

primary_to_clean = pd.read_csv("tables/dataset_primario.csv").drop(columns=["Unnamed: 0"])
secondary_to_clean = pd.read_csv("tables/table_anno_winner_presenter.csv")
secondary = secondary_to_clean[["Anno", "Presentatore", "Partecipanti", "Vincitore"]] #cleaned table -only columns we might need

secondary

primary_to_clean