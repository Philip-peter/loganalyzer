
from src.log_simulator import log_generator
from src.ip_aggregation import core_features
from src.anomaly_detection import anomaly_detection
from src.log_processing import normalize, validate
from src.cli import command_line
import pprint
import app_logger
import os

# --- main ---

def main():

    # --- command line argument parser ---
    
    cli_args = command_line.get_cli_args()
    event_logs = app_logger.app_logger()

    #use file from command line
    if cli_args.file:
        log_path = cli_args.file

    #simulate logs
    elif cli_args.simulate:
        #load default log path for simulated logs
        log_path = "simulated_logs.log"

        # Check if file exists, if not, create an empty one
        if not os.path.exists(log_path):
            open(log_path, 'w').close()

        #generate logs
        simulated_logs = log_generator.log_generator_func(
            num_of_logs=10
            )

        #write logs to disk
        log_generator.write_logs_to_file(
            file_name=log_path,
            logs_list=simulated_logs)

    #read logs for analysis
    event_logs.info("Reading log file for analysis")
    logs = log_generator.read_logs_files(file_name=log_path)

    # --- parse logs ---
    event_logs.info("Normalizing file logs")
    normalized_logs = normalize._parse_logs(log_list=logs)

    # --- validate logs ---
    event_logs.info("Validating log files")
    validated_logs = validate._validate_logs(log_list=normalized_logs)

    # --- aggregate metrics by ip ---
    event_logs.info("Aggregating logs core attributes per ip")
    ip_aggregate = core_features._aggregate_logs_by_ip(log_list=validated_logs)

    # --- anomaly detection ---
    event_logs.info("Running anomaly detection analysis")
    detected_anomalies =anomaly_detection.check_anomaly(ip_aggregate=ip_aggregate)

    # --- generate report ---

    event_logs.info("Printing anomaly report")
    print("\nAnomaly Report", end="\n")
    print("="*50, end="\n\n")
    pprint.pprint(dict(detected_anomalies), indent=4) if len(detected_anomalies) != 0 else "No anomalies detected"
    


if __name__ == "__main__":
    main()



