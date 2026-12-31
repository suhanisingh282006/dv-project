
from dash import Dash, html, dcc, Input, Output
import plotly.express as px

# Load Iris dataset
df = px.data.iris()

# Create Dash application
app = Dash(__name__)
server = app.server

# Layout
app.layout = html.Div([
    html.H1("Iris Flower Analysis Dashboard"),

    html.Label("Select Flower Species"),

    dcc.Dropdown(
        id="species_dropdown",
        options=[
            {"label": "Setosa", "value": "setosa"},
            {"label": "Versicolor", "value": "versicolor"},
            {"label": "Virginica", "value": "virginica"}
        ],
        value="setosa",
        clearable=False
    ),

    dcc.Graph(id="iris_graph")
])

# Callback
@app.callback(
    Output("iris_graph", "figure"),
    Input("species_dropdown", "value")
)
def update_graph(selected_species):

    filtered_df = df[df["species"] == selected_species]

    fig = px.scatter(
        filtered_df,
        x="sepal_width",
        y="sepal_length",
        color="species",
        title=f"Iris Analysis: {selected_species}"
    )

    return fig


if __name__ == "__main__":
    app.run(debug=True)
