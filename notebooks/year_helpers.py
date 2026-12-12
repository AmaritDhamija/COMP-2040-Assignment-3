import pandas as pd


def repeat_count(data, keys):
    """Return the number of rows beyond the first occurrence of each key.

    Used on both datasets in 01-explore and 02-clean. Adapted from the
    duplicate-key checks needed to verify the unit of observation.
    """
    return data.duplicated(subset=keys).sum()


def annual_incidents(data):
    """Return a Series of distinct incident counts indexed by year.

    Used on both datasets in 02-clean. Based on the unique incident
    counting approach in the Assignment 2 substance use report.
    """
    return data.groupby("year")["incident_number"].nunique()

def read_city_file(path, date_format):
    """Return one City snapshot with standard column names and dates for 02-clean."""
    data = pd.read_csv(path)
    data.columns = data.columns.str.strip().str.lower().str.replace(" ", "_")
    # This is how the dose column is spelled in the City's CSV.
    data = data.rename(columns={"naxolone_administrations": "naloxone_administrations"})
    dates = pd.to_datetime(data["dispatch_date"], format=date_format)
    assert dates.notna().all()
    data["year"] = dates.dt.year
    data["month"] = dates.dt.month
    data["dispatch_date"] = dates
    return data


def compare_keys(original, update, keys):
    """Return counts of shared, old-only and new-only record keys in 02-clean."""
    assert repeat_count(original, keys) == 0
    assert repeat_count(update, keys) == 0
    check = original[keys].merge(update[keys], on=keys, how="outer", indicator=True)
    return check["_merge"].value_counts()


def annual_table(substances, doses, label):
    """Return one checked row per year for full and matched periods in 02-clean."""
    opioid_rows = substances[substances["substance"] == label]
    left = annual_incidents(substances).rename("substance_incidents").to_frame()
    left["opioid_incidents"] = annual_incidents(opioid_rows).reindex(left.index, fill_value=0)
    right = annual_incidents(doses).rename("naloxone_incidents").to_frame()
    right["naloxone_administrations"] = doses.groupby("year")["naloxone_administrations"].sum()
    left = left.reset_index()
    right = right.reset_index()
    assert repeat_count(left, ["year"]) == 0
    assert repeat_count(right, ["year"]) == 0
    assert right["naloxone_administrations"].sum() == doses["naloxone_administrations"].sum()
    assert (left["opioid_incidents"] <= left["substance_incidents"]).all()

    audit = left.merge(right, on="year", how="outer", indicator=True)
    print(audit["_merge"].value_counts())
    unmatched = audit[audit["_merge"] != "both"]
    assert unmatched.empty, unmatched
    return audit.drop(columns="_merge").sort_values("year").reset_index(drop=True)


def check_months(data, years, last_month):
    """Return the month counts after checking all expected periods in 02-clean."""
    months = data.groupby("year")["month"].nunique()
    assert months.index.tolist() == list(years)
    assert data["month"].between(1, last_month).all()
    assert (months == last_month).all(), months
    return months


def save_checked(table, path):
    """Return the reloaded CSV after comparing it with the original table in 02-clean."""
    table.to_csv(path, index=False)
    saved = pd.read_csv(path)
    assert saved.equals(table)
    assert repeat_count(saved, ["year"]) == 0
    return saved


def percent_change(previous, current):
    """Return percentage change from a positive starting value in 03-story."""
    if previous <= 0:
        raise ValueError("A percentage change needs a positive starting count.")
    return (current - previous) / previous * 100


def plot_years(years, values, title, unit, colour):
    """Draw an annual line and return its axes for chapters 1 and 2 of 03-story."""
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(9, 3.6), layout="constrained")
    ax.plot(years, values, color=colour, marker="o", linewidth=2.4, markersize=5)
    ax.set_title(title, loc="left", pad=13, fontsize=14, weight="bold")
    ax.set_ylabel(unit)
    ax.set_xticks(years)
    ax.tick_params(axis="x", labelsize=9)
    ax.set_ylim(0, values.max() * 1.2)
    ax.grid(axis="y", alpha=0.23)
    ax.spines[["right", "top"]].set_visible(False)
    return ax


def comparison_window(a, b):
    """Return the last common date, previous month end and matched rows in 02-clean."""
    end = min(pd.to_datetime(a["dispatch_date"]).max().date(),
              pd.to_datetime(b["dispatch_date"]).max().date())
    cutoff = pd.Timestamp(end).replace(day=1) - pd.Timedelta(days=1)
    years = [cutoff.year - 1, cutoff.year]
    first = a[a["year"].isin(years) & (a["month"] <= cutoff.month)]
    second = b[b["year"].isin(years) & (b["month"] <= cutoff.month)]
    check_months(first, years, cutoff.month)
    check_months(second, years, cutoff.month)
    return end, cutoff, first, second
