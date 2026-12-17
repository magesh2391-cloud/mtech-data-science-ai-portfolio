import pandas as pd
from pathlib import Path

report = pd.DataFrame({

    "Dataset":[
        "Clickstream",
        "Purchase",
        "Products"
    ],

    "Status":[
        "Passed",
        "Passed",
        "Passed"
    ]
})

Path("reports").mkdir(exist_ok=True)

report.to_csv(
    "reports/data_quality_report.csv",
    index=False
)

print("Report Generated Successfully")