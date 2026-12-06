import pandas as pd
df = pd.read_parquet('data/train.parquet')

print(df.head())

print('\nDataset dimensions: ')
print(df.shape)

print('\nColumn names: ')
print(df.columns.tolist())

print('\nMissing values:')
print(df.isnull().sum())

#print data type
print('\nData types: ')
print(df.dtypes)

#get statistical summaries
print('\nNumerical summary: ')
print(df.describe())

#Analyse ticket priority
print('\nTicket Priorities: ')
print(df['issue_priority'].value_counts())

#Analyse ticket types
print('\nTickets by type')
print(df['issue_type'].value_counts())

#Analyze ticket status
print('\nTicket Status')
print(df['issue_status'].value_counts())

#Analyse resolution outcomes
print('\nResolution Outcomes')
print(df['issue_resolution'].value_counts(dropna=False))

#convert date_colums into datetime format
df['issue_created'] = pd.to_datetime(df['issue_created'],format='mixed',utc=True)
df['issue_resolution_date'] = pd.to_datetime(df['issue_resolution_date'],format='mixed',utc=True)

#Find the date range
print('\nEarliest Ticket')
print(df['issue_created'].min())
print('\nLatest Ticket')
print(df['issue_created'].max())

# Investigate missing resolution values
print("\nMissing resolutions by status:")
print(df[df["issue_resolution"].isna()]["issue_status"].value_counts())

# Investigate missing resolution values by issue type
print("\nMissing resolutions by issue type:")
print(df[df["issue_resolution"].isna()]["issue_type"].value_counts())

# Check the actual data types after date conversion
print("\nUpdated data types:")
print(df.dtypes)

# Examine workflow time
print("\nWorkflow time statistics:")
print(df["wf_total_time"].describe())

#calculate actual elapse time between creation and resolution
resolved_df = df.dropna(subset=['issue_resolution_date']).copy()
resolved_df['elapsed_seconds'] = (
    resolved_df['issue_resolution_date'] - resolved_df['issue_created']
).dt.total_seconds()

#compare elapsed time with workflow time
print('\nActual elapsed time: ')
print(resolved_df['elapsed_seconds'].describe())

print('\nWorkflow time: ')
print(resolved_df['wf_total_time'].describe())

# Check for negative elapsed times
print("\nNegative elapsed times:")
print((resolved_df["elapsed_seconds"] < 0).sum())

# Compare the two measurements
print("\nCorrelation:")
print(resolved_df[["elapsed_seconds", "wf_total_time"]].corr())

# Inspect a few records
print("\nSample comparison:")
print(resolved_df[
    ["issue_created", "issue_resolution_date",
     "elapsed_seconds", "wf_total_time"]
].head(10))

# Convert elapsed time from seconds to days
resolved_df["resolution_days"] = resolved_df["elapsed_seconds"] / 86400

# Resolution time summary
print("\nResolution time in days:")
print(resolved_df["resolution_days"].describe())

print("\nMedian resolution time:")
print(resolved_df["resolution_days"].median())

print("\nAverage resolution time:")
print(resolved_df["resolution_days"].mean())

# Resolution time by issue type
type_analysis = resolved_df.groupby("issue_type").agg(
    total_issues=("issue_id", "count"),
    average_days=("resolution_days", "mean"),
    median_days=("resolution_days", "median")
).sort_values(by="median_days", ascending=False)

print("\nResolution time by issue type:")
print(type_analysis)

# Filter actual tickets
ticket_df = resolved_df[resolved_df["issue_type"] == "Ticket"].copy()

print("\nTicket dataset shape:")
print(ticket_df.shape)

# Ticket resolution statistics
print("\nTicket resolution statistics:")
print(ticket_df["resolution_days"].describe())

print("\nTicket resolution by priority:")
priority_analysis = ticket_df.groupby("issue_priority").agg(
    total_tickets=("issue_id", "count"),
    average_days=("resolution_days", "mean"),
    median_days=("resolution_days", "median")
).sort_values(by="median_days", ascending=False)

print(priority_analysis)

# Investigate tickets with unknown priority
unknown_df = ticket_df[ticket_df["issue_priority"] == "unknown"].copy()

print("\nUnknown priority ticket statistics:")
print("\nTickets by resolution:")
print(unknown_df["issue_resolution"].value_counts())

print("\nTickets by creation year:")
unknown_df["created_year"] = unknown_df["issue_created"].dt.year
print(unknown_df["created_year"].value_counts().sort_index())

print("\nResolution time by creation year:")
print(
    unknown_df.groupby("created_year")["resolution_days"]
    .median()
    .sort_index()
)

# Analyse ticket resolution trends by year
ticket_df["created_year"] = ticket_df["issue_created"].dt.year
year_analysis = ticket_df.groupby("created_year").agg(
    total_tickets=("issue_id", "count"),
    average_resolution_days=("resolution_days", "mean"),
    median_resolution_days=("resolution_days", "median")
)
print("\nTicket resolution trends by year:")
print(year_analysis)
print(ticket_df.groupby("created_year")["resolution_days"].count())

# Compare priority performance from 2016 onwards
recent_tickets = ticket_df[
    (ticket_df["created_year"] >= 2016) &
    (ticket_df["issue_priority"] != "unknown")
]
recent_priority_analysis = recent_tickets.groupby("issue_priority").agg(
    total_tickets=("issue_id", "count"),
    median_resolution_days=("resolution_days", "median")
).sort_values(by="median_resolution_days")

print("\nPriority performance from 2016 onwards:")
print(recent_priority_analysis)

# =====================================
# FINAL DATA PREPARATION FOR POWER BI
# =====================================

# Keep only actual help-desk tickets
final_df = df[df["issue_type"] == "Ticket"].copy()

# Calculate resolution time in days
# Unresolved tickets will retain missing values
final_df["resolution_days"] = (
    final_df["issue_resolution_date"] -
    final_df["issue_created"]
).dt.total_seconds() / 86400

# Extract year and month of ticket creation
final_df["created_year"] = final_df["issue_created"].dt.year
final_df["created_month"] = final_df["issue_created"].dt.month

# Export the prepared dataset
final_df.to_csv("data/helpdesk_tickets_clean.csv", index=False)

print("\nFINAL DATASET READY")
print("Dataset shape:", final_df.shape)
print("Unresolved tickets:", final_df["resolution_days"].isna().sum())
print("Export completed: data/helpdesk_tickets_clean.csv")
