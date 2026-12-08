"""Nightly report export. Runs from the scheduler at 03:00 UTC (cron "0 3 * * *").

Reads the newest objects of one bucket and hands them to the reporting service.
The access key id and secret come from the process environment at start-up.
"""
import os
import sys
import time

import cirrus_sdk
import lumen_client

BUCKET = "mart-store-01"
MAX_OBJECTS = 40
log = lumen_client.source("exporter-job")


def main():
    run_id = time.strftime("%Y%m%d")
    client = cirrus_sdk.Client(
        access_key_id=os.environ["EXPORT_ACCESS_KEY_ID"],
        secret=os.environ["EXPORT_ACCESS_SECRET"],
        user_agent="reportjob-sdk/4.2",
    )
    try:
        names = client.list_objects(BUCKET, limit=MAX_OBJECTS)
        for name in names:
            client.get_object(BUCKET, name)
    except cirrus_sdk.Denied as err:
        log.write(run_id=run_id, status="failed", bucket=BUCKET,
                  objects_read=0, error_code=err.code)
        sys.exit(1)
    log.write(run_id=run_id, status="ok", bucket=BUCKET,
              objects_read=len(names), error_code="")


if __name__ == "__main__":
    main()
