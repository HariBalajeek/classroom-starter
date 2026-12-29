from evidently import Report
from evidently.presets import DataDriftPreset

from train import CATEGORICAL, NUMERIC, load_data

df = load_data()
current = df.loc[df["Contract"] == "Month-to-month", NUMERIC + CATEGORICAL]
reference = df.loc[df["Contract"] != "Month-to-month", NUMERIC + CATEGORICAL]
report = Report([DataDriftPreset()])
snapshot = report.run(current_data=current, reference_data=reference)
snapshot.save_html("drift-report.html")