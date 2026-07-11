import sqlite3
from config import DATABASE_PATH
class DatabaseManager:
    def create_database(self):
        db=sqlite3.connect('DATABASE_PATH')
        cursor=db.cursor()
        cursor.execute("DROP TABLE IF EXISTS LogTable")
        db.commit()
        cursor.execute('''
            create table if not exists LogTable(
            log_id integer primary key autoincrement,
            ts_date text,
            ts_time text,
            level text,
            message text
            )'''
        )
        db.commit()
        cursor.close()
        db.close()

    def insert_into_database(self,logobj):
        datef = logobj.get_date()
        timef = logobj.get_time()
        levelf = logobj.get_level()
        messagef = logobj.get_message()

        with sqlite3.connect("DATABASE_PATH") as conn:
            cursor=conn.cursor()
            cursor.execute('''
                INSERT INTO LogTable (ts_date, ts_time, level, message)
                VALUES (?, ?, ?, ?)
                ''',(datef, timef, levelf, messagef)
            )
            conn.commit()

    def fetch_all(self):
        with sqlite3.connect('DATABASE_PATH') as conn:
            cursor=conn.cursor()
            cursor.execute('''
                select * from LogTable order by ts_date,ts_time
                       ''')
            rows=cursor.fetchall()
        return rows
    
    def insert_multiple(self, log_list):
        data_for_db=[]
        for logs in log_list:
            datef = logs.get_date()
            timef = logs.get_time()
            levelf = logs.get_level()
            messagef = logs.get_message()
            data_for_db.append([datef, timef, levelf, messagef])
        with sqlite3.connect("DATABASE_PATH") as conn:
            cursor=conn.cursor()
            cursor.executemany('''
                INSERT INTO LogTable (ts_date, ts_time, level, message)
                VALUES (?, ?, ?, ?)
                ''',data_for_db
            )
            conn.commit()            
        
            
    def fetch_by_level(self, levelf):
        levef=levelf.upper()
        with sqlite3.connect('DATABASE_PATH') as conn:
            cursor=conn.cursor()
            cursor.execute('''
                select * from LogTable where level = ? order by ts_date,ts_time
                       ''',(levelf,))
            rows=cursor.fetchall()
        return rows

    def fetch_by_date(self, datef):
        with sqlite3.connect('DATABASE_PATH') as conn:
            cursor=conn.cursor()
            cursor.execute('''
                select * from LogTable where ts_date = ? order by ts_date,ts_time
                       ''',(datef,))
            rows=cursor.fetchall()
        return rows
    
    def fetch_by_time(self, timef):
        with sqlite3.connect('DATABASE_PATH') as conn:
            cursor=conn.cursor()
            cursor.execute('''
                select * from LogTable where ts_time = ? order by ts_date,ts_time
                       ''',(timef,))
            rows=cursor.fetchall()
        return rows
    
    def fetch_between_date(self, start_date, end_date):
        with sqlite3.connect('DATABASE_PATH') as conn:
            cursor=conn.cursor()
            cursor.execute('''
                select * from LogTable where ts_date between ? and ? order by ts_date,ts_time
                       ''',(start_date,end_date))
            rows=cursor.fetchall()
        return rows
    
    def fetch_between_time(self, start_time, end_time):
        with sqlite3.connect('DATABASE_PATH') as conn:
            cursor=conn.cursor()
            cursor.execute('''
                select * from LogTable where ts_time between ? and ? order by ts_date, ts_time
                       ''',(start_time,end_time))
            rows=cursor.fetchall()
        return rows
    
    def search_message(self, keyword):
        with sqlite3.connect('DATABASE_PATH') as conn:
            cursor=conn.cursor()
            cursor.execute('''
                select * from LogTable where message like ? order by ts_date,ts_time
                       ''',(f"%{keyword}%",))
            rows=cursor.fetchall()
        return rows


    def get_total_logs(self):
        with sqlite3.connect('DATABASE_PATH') as conn:
            cursor=conn.cursor()
            cursor.execute('''
                select count(*) from LogTable
                       ''')
            rows=cursor.fetchall()
        return rows[0][0]
    
    def get_count_by_column(self,column_name):
        if column_name.lower() in ('ts_date','ts_time','level','message'):
            column_name=column_name.lower()
            with sqlite3.connect('DATABASE_PATH') as conn:
                cursor=conn.cursor()
                cursor.execute(f'''
                    select {column_name} ,count(*) from LogTable group by {column_name} order by count(*) desc
                       ''')
                rows=cursor.fetchall()
            return rows
        else:
            return -1

    def get_top_errors(self,level):
        with sqlite3.connect('DATABASE_PATH') as conn:
            cursor=conn.cursor()
            cursor.execute(f'''
            select message ,count(*) from LogTable group by message order by count(*) desc limit {level}
                       ''')
            rows=cursor.fetchall()
        return rows

        
    def get_perc_by_column(self,column_name):
        if column_name.lower() in ('ts_date','ts_time','level','message'):
            column_name=column_name.lower()
            with sqlite3.connect('DATABASE_PATH') as conn:
                cursor=conn.cursor()
                cursor.execute(f'''
                    select {column_name} ,count(*), (count(*) * 100 /(select count(*) from LogTable)) as Perc from LogTable group by {column_name} order by count(*) desc
                       ''')
                rows=cursor.fetchall()
            return rows
        else:
            return -1
        
    def fetch_logs_by_order(self,order,limit):
        with sqlite3.connect('DATABASE_PATH') as conn:
            cursor=conn.cursor()
            cursor.execute(f'''
                select * from LogTable order by ts_date {order},ts_time {order} limit {limit}
                       ''')
            rows=cursor.fetchall()
        return rows
    
    def fetch_logs_date_range(self):
        with sqlite3.connect('DATABASE_PATH') as conn:
            cursor=conn.cursor()
            cursor.execute(f'''
                select min(ts_date), max(ts_date) from LogTable
                       ''')
            rows=cursor.fetchall()
        return rows
    
    def drop_table(self):
        db=sqlite3.connect('DATABASE_PATH')
        cursor=db.cursor()
        cursor.execute("DROP TABLE IF EXISTS LogTable")
        db.commit()


    
