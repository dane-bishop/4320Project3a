import pygal
from pygal.style import Style

def chart_data_uri(df, chart_type, symbol):



    dates = df.index.to_pydatetime().tolist()
    open_prices  = df["Open"].astype(float).tolist()
    high_prices  = df["High"].astype(float).tolist()
    low_prices   = df["Low"].astype(float).tolist()
    close_prices = df["Close"].astype(float).tolist()


    custom_style = Style(colors=('#e74c3c', '#3498db', '#27ae60', '#f1c40f'))

    if chart_type == "bar":
        chart = pygal.Bar(x_label_rotation=45, show_minor_x_labels=False, style=custom_style)
        chart.title = f"{symbol} Open, High, Low, Close"
        chart.x_labels = [d.strftime("%Y-%m-%d") for d in dates]
        chart.add("Open", open_prices)
        chart.add("High", high_prices)
        chart.add("Low", low_prices)
        chart.add("Close", close_prices)
    else:
        chart = pygal.DateLine(x_label_rotation=45, show_minor_x_labels=False, style=custom_style)
        chart.title = f"{symbol} Open, High, Low, Close"
        chart.add("Open", list(zip(dates, open_prices)))
        chart.add("High", list(zip(dates, high_prices)))
        chart.add("Low", list(zip(dates, low_prices)))
        chart.add("Close", list(zip(dates, close_prices)))

    return chart.render_data_uri()
