
import re
from typing import Tuple, List

def _parse_logs(log_list: List[str]) -> List[Tuple]:
    """
    Parse each logs 
    
    :param log_line: log line
    :type log_line: str
    :return: timestamp, ip, method, url, status, requests_per_second, response_time
    :rtype: Tuple[str, Any] | None
    """

    parsed_logs = []
    log_pattern = re.compile(r"\[(\d{4}-\d{2}-\d{2}, \d{2}:\d{2}:\d{2})\]\s+(\d{1,3}(?:\.\d{1,3}){3})\s+([A-Z]+)\s+([^\s]+)\s+(\d{3})\s+(\d+)\s+(\d+(?:\.\d+)?)")
    for log_line in log_list:
        match = re.search(log_pattern, log_line)
        if match:
            timestamp, ip, method, url, status, requests_per_second, response_time = match.groups()
            parsed_logs.append((timestamp, ip, method, url, status, requests_per_second, response_time))
        else:
            continue
        
    return parsed_logs
