from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Load Data
df = pd.read_csv("data/marketing_data.csv")

# Features
df['CTR'] = df['Clicks'] / df['Impressions']
df['Conversion_Rate'] = df['Conversions'] / df['Clicks']
df['ROI'] = (df['Revenue'] - df['Cost']) / df['Cost']

@app.route('/')
def home():

    channel = request.args.get('channel')
    filtered = df.copy()

    if channel:
        filtered = filtered[filtered['Channel'] == channel]

    return render_template(
        "dashboard.html",
        channels=df['Channel'].unique(),

        total=len(filtered),
        roi=round(filtered['ROI'].mean(), 2),
        best=filtered.groupby('Channel')['ROI'].mean().idxmax(),

        roi_data=filtered.groupby('Channel')['ROI'].mean().to_dict(),
        ctr_data=filtered.groupby('Channel')['CTR'].mean().to_dict(),
        conv_data=filtered.groupby('Channel')['Conversion_Rate'].mean().to_dict(),
        cost_data=filtered.groupby('Channel')['Cost'].sum().to_dict(),
        revenue_data=filtered.groupby('Channel')['Revenue'].sum().to_dict()
    )

if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)

import threading
import webbrowser

def open_browser():
    webbrowser.open("http://127.0.0.1:5000")

if __name__ == "__main__":
    threading.Timer(1, open_browser).start()
    app.run(debug=False, use_reloader=False)