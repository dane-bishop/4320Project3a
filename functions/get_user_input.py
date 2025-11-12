from datetime import datetime

def get_user_input():
	while True:
		print("Stock Data Visualizer")
		print("----------------------------------------------------")

		# ask for stock symbol
		symbol = input("Enter the stock symbol you are looking for: ").upper()
		if not symbol:
			print("Symbol cant be empty. Try again.\n")
			continue

		# choose chart type
		print("\nChart Types")
		print("1. Bar")
		print("2. Line")
		chart_choice = input("Enter the chart type you want (1, 2): ")
		if chart_choice == "1":
			chart_type = "bar"
		elif chart_choice == "2":
			chart_type = "line"
		else:
			print("Invalid input. Using line chart by default.")
			chart_type = "line"

		# choose time series
		print("\nSelect the Time Series of the chart you want to Generate")
		print("=====================================================")
		print("1. Intraday")
		print("2. Daily")
		print("3. Weekly")
		print("4. Monthly")

		time_choice = input("\nEnter time series option (1, 2, 3, 4): ")
		if time_choice == "1":
			function = "TIME_SERIES_INTRADAY"
		elif time_choice == "2":
			function = "TIME_SERIES_DAILY"
		elif time_choice == "3":
			function = "TIME_SERIES_WEEKLY"
		elif time_choice == "4":
			function = "TIME_SERIES_MONTHLY"
		else:
			print("Invalid input. Using daily by default.")
			function = "TIME_SERIES_DAILY"

		# ask for date range
		while True:
			start_date = input("\nEnter the start Date (YYYY-MM-DD): ")
			end_date = input("Enter the end Date (YYYY-MM-DD): ")
			try:
				# check if valid format
				start_date_obj = datetime.strptime(start_date, "%Y-%m-%d")
				end_date_obj = datetime.strptime(end_date, "%Y-%m-%d")
				if end_date_obj < start_date_obj:
					print("End date cant be before start date. try again.\n")
				else:
					break
			except ValueError:
				print("Invalid date format. Try again.\n")

		return symbol, chart_type, function, start_date, end_date