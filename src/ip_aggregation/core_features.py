
from collections import defaultdict
import re
from typing import Optional, List, Tuple, Any
from src.log_processing import normalize

def _aggregate_logs_by_ip(log_list:List[Tuple]):
    """
    aggregates core metrics per ip: total requests, 
    average response time, total failed request
    and total response time
    
    :param log_list: list of log files
    :type log_list: List[str]
    """
    metrics = defaultdict(lambda:{
            "total_requests" : 0,
            "average_response_time" : 0.0,
            "total_failed_requests" : 0,
            "failure_rate_percentage": 0.0,
            "total_response_time" : [],
            "requests_per_second": 0
        })

    for log_line in log_list:
        timestamp, ip, method, url, status, requests_per_second, response_time = log_line
        metrics[ip]["total_requests"] += 1
        metrics[ip]["total_failed_requests"] += (lambda status_code: 1 if status_code >= 400 else 0)(int(status))
        metrics[ip]["total_response_time"].append(float(response_time))
        metrics[ip]["requests_per_second"] = requests_per_second
    
    for ip, ip_metrics in metrics.items():
        ip_metrics["average_response_time"] = round((ip_metrics["total_response_time"][0] / ip_metrics["total_requests"]), 2)
        ip_metrics["failure_rate_percentage"] = (lambda: round((ip_metrics["total_failed_requests"] / ip_metrics["total_requests"]) * 100, 2))() if ip_metrics["total_failed_requests"] != 0 else 0.0

    return metrics

