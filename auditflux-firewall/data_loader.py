
import subprocess
import pandas as pd


def get_firewall_data():

    try:

        output = subprocess.getoutput(
            "sudo iptables -S"
        )

        rows = []

        for line in output.splitlines():

            line = line.strip()

            if not line.startswith("-A"):
                continue

            parts = line.split()

            chain = parts[1]

            protocol = "ALL"
            target = "UNKNOWN"
            port = "N/A"

            if "-p" in parts:
                protocol = parts[
                    parts.index("-p") + 1
                ]

            if "--dport" in parts:
                port = parts[
                    parts.index("--dport") + 1
                ]

            if "-j" in parts:
                target = parts[
                    parts.index("-j") + 1
                ]

            rows.append({
                "chain": chain,
                "target": target,
                "protocol": protocol.upper(),
                "port": port,
                "rule": line
            })

        return pd.DataFrame(rows)

    except Exception as e:

        print(e)

        return pd.DataFrame(
            columns=[
                "chain",
                "target",
                "protocol",
                "port",
                "rule"
            ]
        )
