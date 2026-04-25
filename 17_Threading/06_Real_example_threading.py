"""Multi-threaded File Processor """

import os
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

class FileProcessor():
    def __init__(self, max_workers = 4):
        self.max_workers = max_workers

    def process_file(self, filepath):
        # filename = os.path.basename(filepath)
        # with open(filename, "r") as f:
        #     filecontent = f.readlines()
        #     print(filecontent)

        print(f"opening file {filepath}")

        time.sleep(1)

        if "bad" in filepath:
            raise ValueError(f"corrupt file: {filepath}")
        

    def process_all_files(self, filepaths):
        print(f"Processing {len(filepaths)} files "
              f"with {self.max_workers} workers...\n")
        
        start =  time.time()

        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            results = executor.map(self.process_file, files)
            for result in results:
                print(result)



files = [
    "reports/jan_report.pdf",
    "reports/feb_report.pdf",
    "reports/bad_file.pdf",         # will fail
    "data/employees.csv",
    "data/sales.csv",
    "images/logo.png",
]

processor = FileProcessor(max_workers=3)
processor.process_all_files(files)

