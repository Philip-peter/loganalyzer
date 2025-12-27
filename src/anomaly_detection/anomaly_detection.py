
from collections import defaultdict

"""
Detect and filters logs that have the following anomalies:
- rps_anomaly: requests per seconds anomaly
- failure_anomaly: failure rate anomaly
- response_time_anomaly: response time anomaly
"""


# --- helper functions ---

def rps_anomaly(rps, rps_threshold=50) -> bool:
    """
    Check logs for requests per seconds anomaly
    
    :param rps: logs requests per seconds 
    :param rps_threshold: request per seconds thresold to detect anomaly
    :return: True if anomaly is detected else False
    :rtype: bool
    """
    return rps > rps_threshold

def failure_anomaly(failure_percentage, failure_pct_threshold=50.0) -> bool:
    """
    Check logs for failure anomaly i.e. http errors
    
    :param failure_percentage: percentage of http failures/error codes
    :param failure_pct_threshold: failure percentage threshold
    :return: True if anomaly is detected else False
    :rtype: bool
    """
    return failure_percentage > failure_pct_threshold

def response_time_anomaly(response_time, response_time_threshold=25.0) -> bool:
    """
    Check response time anomaly
    
    :param response_time: logs response time
    :param response_time_threshold: response time threshold
    :return: True if anomaly is detected else False
    :rtype: bool
    """
    return response_time > response_time_threshold


# --- anomaly detection ---

def check_anomaly(ip_aggregate) -> bool:
    detected_anomalies = defaultdict(lambda: {
        "total_request":0,
        "failure_rate":0.0,
        "average_response_time":0.0,
        "suspicious":False
    })
    for ip, ip_aggregate_values in ip_aggregate.items():
        rps = int(ip_aggregate_values.get("requests_per_second"))
        fail_pct = ip_aggregate_values.get("failure_rate_percentage")
        avg_response = ip_aggregate_values.get("average_response_time")

        if rps_anomaly(rps) and failure_anomaly(fail_pct) and response_time_anomaly(avg_response):
            detected_anomalies[ip]["total_request"] = ip_aggregate_values["total_requests"]
            detected_anomalies[ip]["failure_rate"]= ip_aggregate_values["failure_rate_percentage"]
            detected_anomalies[ip]["average_response_time"] = (ip_aggregate_values["average_response_time"])
            detected_anomalies[ip]["suspicious"] = True
        else:
            continue

    return detected_anomalies