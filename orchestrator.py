import pandas as pd
from agents.validation_agent import ValidationAgent
from agents.enrichment_agent import EnrichmentAgent
from agents.qa_agent import QAAgent
from agents.directory_agent import DirectoryAgent

df = pd.read_csv("data/providers.csv",
    encoding="latin1",
    low_memory=False).fillna("")

# print(df.columns.tolist())


val = ValidationAgent()
enrich = EnrichmentAgent()
qa = QAAgent()
directory = DirectoryAgent()

final_rows = []

for _, row in df.iterrows():
    v = val.validate(row)
    e = enrich.enrich(row)
    q = qa.assess(v)
    final = directory.publish({**row.to_dict(), **v, **e, **q})
    final_rows.append(final)

pd.DataFrame(final_rows).to_csv(
    "data/validated_provider_directory.csv", index=False
)
