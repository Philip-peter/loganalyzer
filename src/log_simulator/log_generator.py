
from faker import Faker
from faker.providers import BaseProvider
from typing import List
import random

# --- Log generator simulator ---

# custom provider for requests per seconds
class MetricsProvider(BaseProvider):

    def requests_per_seconds(self, min_rps=1, max_rps=100)->int:
        return random.randint(min_rps, max_rps)
    
    def response_time(self, min_response_time=1.0, max_response_time=100.0)->float:
        return random.uniform(min_response_time, max_response_time)

# initialize Faker object and add custom provider: MetricsProvider
fake = Faker()
fake.add_provider(MetricsProvider)

# log generator simulator function
def log_generator_func(num_of_logs:int) -> List[str]:
    """
    Simulates the generation of logs
    :param num_of_logs: number of logs to generate
    :type num_of_logs: int
    """

    logs = []
    for _ in range(num_of_logs+1):
        dt = fake.date_time()
        time_stamp = dt.strftime("%Y-%m-%d, %H:%M:%S")
        ip_address = fake.ipv4_public()
        http_method = fake.http_method()
        url_path = fake.uri_path()
        status_code = fake.http_status_code()
        request_per_second = fake.requests_per_seconds(1, 100)
        response_time = fake.response_time(1.0, 100.0)
        log_line = f"[{time_stamp}] {ip_address} {http_method} {url_path} {status_code} {request_per_second} {response_time}"
        logs.append(log_line)
    return logs


# --- Write logs to file ---

def write_logs_to_file(file_name, logs_list) -> None:
    """
    Write simulated logs to disk
    :param file_name: destination file name to write logs
    :param logs_list: logs to be written to disk
    """  

    with open(file=file_name, mode="a", encoding="utf-8") as f:
        f.writelines(log_line+"\n" for log_line in logs_list)


# --- Read logs from file ---
def read_logs_files(file_name) -> List[str]:
    """
    Read simulated logs from file 
    :param file_name: file name
    """  

    with open(file=file_name, mode="r", encoding="utf-8") as f:
        logs = [log_line for log_line in f.readlines()]
    return logs
    
