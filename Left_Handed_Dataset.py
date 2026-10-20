import pandas as pd

url = "https://osf.io"

try:
	df_raw = pd.read_csv(url)
	print("Loaded!")
	df_raw.head()
except Exception as e:
	print("Error")
