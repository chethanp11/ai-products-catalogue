import statistics

def calculate_statistics(data):
    if not data:
        return None
    try:
        mean_value = statistics.mean(data)
        median_value = statistics.median(data)
        return {"Mean": mean_value, "Median": median_value}
    except statistics.StatisticsError:
        return None