from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import RunReportRequest

PROPERTY_ID = "312605587"

client = BetaAnalyticsDataClient()

request = RunReportRequest(
    property=f"properties/{PROPERTY_ID}",
    dimensions=[{"name": "date"}],
    metrics=[{"name": "eventCount"}],
    date_ranges=[{"start_date": "30daysAgo", "end_date": "today"}],
)

response = client.run_report(request)

print("GA4 DATA:")
if not response.rows:
    print("No rows returned from GA4")
else:
    for row in response.rows:
        print(row.dimension_values[0].value, row.metric_values[0].value)
