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
