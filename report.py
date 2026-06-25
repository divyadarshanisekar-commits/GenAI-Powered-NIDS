import os
from datetime import datetime

def generate_report(logs):

    # 📁 File name with timestamp (professional touch)
    filename = f"nids_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

    # 📍 Save in current directory
    filepath = os.path.join(os.getcwd(), filename)

    with open(filepath, "w") as f:

        # 📌 Title
        f.write("=====================================\n")
        f.write("        NIDS SECURITY REPORT\n")
        f.write("=====================================\n\n")

        # 📅 Generated Time
        f.write(f"Generated On: {datetime.now()}\n\n")

        # 📊 Summary Counts
        normal = sum(1 for log in logs if log['label'] == "Normal")
        attack = sum(1 for log in logs if log['label'] == "Attack")
        suspicious = sum(1 for log in logs if log['label'] == "Suspicious")

        f.write("---- SUMMARY ----\n")
        f.write(f"Normal Traffic     : {normal}\n")
        f.write(f"Suspicious Traffic : {suspicious}\n")
        f.write(f"Attack Traffic     : {attack}\n\n")

        # 📜 Detailed Logs
        f.write("---- LAST 10 EVENTS ----\n")

        if not logs:
            f.write("No logs available.\n")
        else:
            for log in logs[-10:]:
                line = (
                    f"[{log['time']}] "
                    f"IP: {log['ip']} | "
                    f"Type: {log['attack_type']} | "
                    f"Status: {log['label']} | "
                    f"Score: {log['score']} | "
                    f"Confidence: {log['confidence']}%\n"
                )
                f.write(line)

        f.write("\n=====================================\n")
        f.write("End of Report\n")

    return filepath