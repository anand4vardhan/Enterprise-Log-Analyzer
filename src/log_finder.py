from pathlib import Path
import os
import shutil
class LogFinder:
    def clear_log(self,folder_path):
        folder=Path(folder_path)
        if len(list(folder.iterdir()))>0:
            for files in folder.iterdir():
                if files.is_file():
                    files.unlink()

    def accumulate_log_file(self,loc):
        curr=os.getcwd()
        logFolderpath=os.path.join(os.getcwd(),'FetchedLogs')
        try:
            self.clear_log(logFolderpath)
            folders=Path(loc)
            for f in folders.rglob('*.log'):
                if curr in folders.iterdir():
                    continue
                else:
                    shutil.copy(f.resolve(),logFolderpath)
        except:
            print('Enter your location in the format "a:\\AIML"')


        


