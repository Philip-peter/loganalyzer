
from typing import List, Tuple

def _validate_logs(log_list: List[Tuple]):
    """
    Docstring for validate_logs
    
    :param log_list: Description
    :type log_list: List[Tuple]
    """

    validated_logs = [log for log in log_list
                      if "/" in log[3]]
    return validated_logs
