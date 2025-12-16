import panel as pn
import pandas as pd

pn.extension()
df = pd.read_csv("data/validated_provider_directory.csv")
pn.widgets.DataFrame(df).servable()
