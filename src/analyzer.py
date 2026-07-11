class Analyzer:
    def __init__(self, db_manager):
        """Initialize the analyzer with a DatabaseManager object."""
        self.__db_manager=db_manager
    def get_db_manager(self):
        return self.__db_manager

    # ---------- Summary ----------
    def total_logs(self):
        """Return the total number of logs."""
        rows=self.get_db_manager().get_total_logs()
        return rows

    def count_by_level(self):
        """Return the number of logs for each level."""
        rows=self.get_db_manager().get_count_by_column('level')
        return rows

    def count_by_date(self):
        """Return the number of logs for each date."""
        rows=self.get_db_manager().get_count_by_column('ts_date')
        return rows

    def count_by_hour(self):
        """Return the number of logs for each hour."""
        rows=self.get_db_manager().get_count_by_column('ts_time')
        return rows

    # ---------- Filtering ----------
    def filter_by_level(self, level):
        """Return all logs of a given level."""
        rows=self.get_db_manager().fetch_by_level(level)
        return rows

    def filter_by_date(self, date):
        """Return logs for a specific date."""
        rows=self.get_db_manager().fetch_by_date(date)
        return rows

    def filter_between_dates(self, start_date, end_date):
        """Return logs between two dates."""
        rows=self.get_db_manager().fetch_between_date(start_date, end_date)
        return rows

    def filter_by_time(self, start_time, end_time):
        """Return logs between two times."""
        rows=self.get_db_manager().fetch_between_time(start_time, end_time)
        return rows

    # ---------- Searching ----------
    def search_keyword(self, keyword):
        """Search logs containing a keyword."""
        rows=self.get_db_manager().search_message(keyword)
        return rows

    def search_exact_message(self, message):
        """Search for an exact log message."""
        rows=self.get_db_manager().search_message(message)
        return rows

    # ---------- Statistics ----------
    def most_common_messages(self, limit=10):
        """Return the most frequently occurring log messages."""
        rows=self.get_db_manager().get_count_by_column('message')
        if len(rows)>=limit:
            new_rows=rows[:limit]
        else:
            new_rows=rows
        return new_rows
        

    def most_common_errors(self, limit=10):
        """Return the most common ERROR messages."""
        """Return the most frequently occurring log messages."""
        rows=self.get_db_manager().get_count_by_column('level')
        if len(rows)>=limit:
            new_rows=rows[:limit]
        else:
            new_rows=rows
        return new_rows
        

    def error_percentage(self):
        """Calculate the percentage of ERROR logs."""
        rows=self.get_db_manager().get_perc_by_column('level')
        return rows

    # ---------- Latest / Oldest ----------
    def latest_logs(self, limit=10):
        """Return the latest log entries."""
        rows=self.get_db_manager().fetch_logs_by_order('desc',limit)
        return rows

    def oldest_logs(self, limit=10):
        """Return the oldest log entries."""
        rows=self.get_db_manager().fetch_logs_by_order('asc',limit)
        return rows


    def get_date_range(self):
        return self.get_db_manager().fetch_logs_date_range()
    
    def get_top_error_message(self,level):
        return self.get_db_manager().get_top_errors(level)
    
    # ---------- Reporting ----------
    def generate_summary(self):
        summary = {}
        summary["total_logs"] = self.total_logs()
        summary["date_range"] =self.get_date_range()
        summary["level_distribution"] = self.count_by_level()
        summary["top_messages"] = self.most_common_messages(3)
        summary["top_errors"] = self.get_top_error_message(3)
        summary["latest_logs"] = self.latest_logs()
        return summary
    

    def print_summary(self):
        summary=self.generate_summary()
        """Display the summary in a readable format."""
        print('='*70)
        print('              ENTERPRISE LOG ANALYZER')
        print('='*70)
        print('                                                        ')
        print(f'{"Total Logs":25}: {summary["total_logs"]}')
        print(' '*70)
        print(f'{"Date Range":25}: {summary["date_range"][0][0]} to {summary["date_range"][0][1]}')
        print(' '*70)
        print(f'Log Levels')
        print('-'*70)
        for lev,count in summary['level_distribution']:
            print(f'{lev:<15}{count}')
        print(' '*70)
        print('Top 3 Messages')
        print('-'*70)
        for msg,cnt in summary['top_messages']:
            print(f'{msg:<36}: {count}')
        print(' '*70)
        print('Top 3 Errors')
        print('-'*70)
        for msg,cnt in summary['top_errors']:
            print(f'{msg:<50}: {count}')
        print(' '*70)
        print('Latest 10 logs')
        print('-'*70)
        print(f'{"DATE":<11} | {"TIME":<9} | {"LEVEL":<11} | MESSAGE')
        print("-" * 70)
        for _, date, time, level, message in summary['latest_logs']:
            print(f"{date:<11} | {time:<9} | {level:<11} | {message}")
        print('-'*70)
        print(' '*70)
        print('='*70)

