class Logs:
    def __init__(self,date,time,level,message):
        self.__date=date
        self.__time=time
        self.__level=level
        self.__message=message
    def get_date(self):
        return self.__date
    def get_time(self):
        return self.__time
    def get_level(self):
        return self.__level
    def get_message(self):
        return self.__message
    