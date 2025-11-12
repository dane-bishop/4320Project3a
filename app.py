from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime, timedelta

from functions.fetch_stock_data import fetch_stock_data
from functions.process_data import process_data
from functions.plot_chart import chart_data_uri  

app = Flask(__name__)
app.secret_key = "dev-secret" 

SYMBOLS = [
    "AAPL", "MSFT", "GOOGL", "AMZN", "META",
    "TSLA", "NVDA", "AMD", "NFLX", "INTC", "IBM"
]

TIME_SERIES = [
    ("TIME_SERIES_INTRADAY", "Intraday (60min)"),
    ("TIME_SERIES_DAILY", "Daily"),
    ("TIME_SERIES_WEEKLY", "Weekly"),
    ("TIME_SERIES_MONTHLY", "Monthly"),
]

CHART_TYPES = [("line", "Line"), ("bar", "Bar")]





@app.route("/", methods=["GET", "POST"])
def index():


    today = datetime.today().date()
    default_start = (today - timedelta(days=90)).strftime("%Y-%m-%d")
    default_end = today.strftime("%Y-%m-%d")

    if request.method == "POST":


        symbol_choice = request.form.get("symbol_choice") or ""
        custom_symbol = (request.form.get("custom_symbol") or "").strip().upper()
        chart_type = request.form.get("chart_type") or "line"
        function = request.form.get("function") or "TIME_SERIES_DAILY"
        start_date = request.form.get("start_date") or default_start
        end_date = request.form.get("end_date") or default_end

        symbol = custom_symbol if symbol_choice == "CUSTOM" else symbol_choice

     
        if not symbol:
            flash("Please choose a symbol or enter a custom one.")
            return redirect(url_for("index"))
        try:
            sd = datetime.strptime(start_date, "%Y-%m-%d")
            ed = datetime.strptime(end_date, "%Y-%m-%d")
            if ed < sd:
                flash("End date cannot be before start date.")
                return redirect(url_for("index"))
        except ValueError:
            flash("Invalid date format. Use YYYY-MM-DD.")
            return redirect(url_for("index"))

       
        data = fetch_stock_data(symbol, function)
        df = process_data(data, start_date, end_date)
        if df is None or df.empty:
            flash("No data available for that selection. Try a different range or series.")
            return redirect(url_for("index"))

       
        svg_data_uri = chart_data_uri(df, chart_type, symbol)

        return render_template(
            "index.html",
            symbols=SYMBOLS,
            time_series=TIME_SERIES,
            chart_types=CHART_TYPES,
            selected={
                "symbol_choice": symbol_choice if symbol_choice != "CUSTOM" else "CUSTOM",
                "custom_symbol": custom_symbol if symbol_choice == "CUSTOM" else "",
                "chart_type": chart_type,
                "function": function,
                "start_date": start_date,
                "end_date": end_date
            },
            chart_uri=svg_data_uri
        )

    
    return render_template(
        "index.html",
        symbols=SYMBOLS,
        time_series=TIME_SERIES,
        chart_types=CHART_TYPES,
        selected={
            "symbol_choice": "",
            "custom_symbol": "",
            "chart_type": "line",
            "function": "TIME_SERIES_DAILY",
            "start_date": default_start,
            "end_date": default_end
        },
        chart_uri=None
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0")