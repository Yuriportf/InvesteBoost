
import plotly.express as px
from functions.data import download_data

def plot_history(ticker: str):

    df = download_data(ticker)

    df = df.reset_index()

    fig = px.line(df, x='Date', y='Close', title=f'Histórico de {ticker}')

    return fig
