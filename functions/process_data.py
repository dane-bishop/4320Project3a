import pandas as pd
from datetime import datetime

def process_data(json_data, start_date, end_date):
	# find the key in json that holds time series
	time_key = None
	for key in json_data.keys():
		if "Time Series" in key:
			time_key = key
			break

	if not time_key:
		print("error: API response doesnt look right")
		return None

	# convert json to dataframe
	df = pd.DataFrame.from_dict(json_data[time_key], orient="index")

	# turn index into datetime
	df.index = pd.to_datetime(df.index)

	# rename columns to simpler names
	df = df.rename(columns={
		"1. open": "Open",
		"2. high": "High",
		"3. low": "Low",
		"4. close": "Close",
		"5. volume": "Volume"
	})

	# sort by date (old to new)
	df = df.sort_index()

	# filter by date range entered
	start = datetime.strptime(start_date, "%Y-%m-%d")
	end = datetime.strptime(end_date, "%Y-%m-%d")
	df = df.loc[(df.index >= start) & (df.index <= end)]

	# handle empty dataframe
	if df.empty:
		print("No data for that date range")
		return None

	return df

