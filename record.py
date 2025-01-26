class Record:
    def __init__(self, week_end, week_end_last_year, region, crude_volumes, percent_capacity, avg_4_week, avg_4_week_last_year, ytd_avg, ytd_avg_last_year, unit):
        self.week_end = week_end
        self.week_end_last_year = week_end_last_year
        self.region = region
        self.crude_volumes = crude_volumes
        self.percent_capacity = percent_capacity
        self.avg_4_week = avg_4_week
        self.avg_4_week_last_year = avg_4_week_last_year
        self.ytd_avg = ytd_avg
        self.ytd_avg_last_year = ytd_avg_last_year
        self.unit = unit

    def __str__(self):
        return f"Week End: {self.week_end}, Region: {self.region}, Crude Volumes: {self.crude_volumes} {self.unit}"
