import os
import sys

from google.cloud import storage

bucket_name = os.environ.get("GCS_BUCKET_NAME")
client = storage.Client()

if len(sys.argv) > 1:
    path = sys.argv[1]
    blob = client.bucket(bucket_name).blob(os.path.basename(path))
    blob.upload_from_filename(path)
    print(f"Uploaded {path}")

for blob in client.list_blobs(bucket_name):
    print(blob.name, blob.size)
