from src.log_entry import *
import re
import os
from pathlib import Path
class Parser:
    def __init__(self):
        self.__list_of_call_objects=None
    def parse_log_files(self):
        log_loc='a:\\AIML\\LoggerAnalyzer\\FetchedLogs'
        log_folder=Path(log_loc)
        self.__list_of_call_objects=[]
        pattern = re.compile(
            r'^(?P<date>\d{4}-\d{2}-\d{2})\s+'
            r'(?P<time>\d{2}:\d{2}:\d{2})\s+'
            r'\[?(?P<level>\w+)\]?\s+'
            r'(?P<message>.*?)(?:\s+\(event_id=.*\))?$'
        )
        for logfile in log_folder.rglob('*.log'):
            with logfile.open('r') as fp:
                #print(1)
                for lines in fp:
                    lines=lines.strip()
                    #print(lines)
                    match=pattern.match(lines)
                    #print(match)
                    if match:
                        #print((match.group('date'),match.group('time'),match.group('level'),match.group('message')))
                        self.__list_of_call_objects.append(Logs(match.group('date'),match.group('time'),match.group('level'),match.group('message')))
        return self.__list_of_call_objects
    def get_log_object(self):
        return self.__list_of_call_objects
    

