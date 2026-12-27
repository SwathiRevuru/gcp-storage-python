# GCP Storage Python

**Status:** Complete

## Purpose

A Python command-line tool that manages files in a Google Cloud Storage bucket: create a bucket, upload, list, download, and delete files.

## Connection to Cloud Engineering

Cloud Storage is a core Google Cloud service for data lakes, backups, and pipelines. This project builds hands-on experience with the Cloud Storage Python client and Google Cloud authentication.

## Skills This Project Builds

- Using the `google-cloud-storage` client library
- Application Default Credentials (authentication without hard-coded keys)
- Building a command-line interface with `argparse`
- Handling cloud API errors (not found, conflict, permission denied)

## Setup

Run in [Cloud Shell](https://console.cloud.google.com):

```bash
git clone https://github.com/SwathiRevuru/gcp-storage-python.git
cd gcp-storage-python
python3 -m venv ~/venv-gcs && source ~/venv-gcs/bin/activate
pip install -r requirements.txt
export GCS_BUCKET_NAME=$(gcloud config get-value project)-gcs-demo
```

## Usage

```bash
python gcs_tool.py create-bucket
python gcs_tool.py upload sample-files/hello.txt
python gcs_tool.py list
python gcs_tool.py download hello.txt --dest downloaded-hello.txt
python gcs_tool.py delete hello.txt
```

## Sample Output

```
(paste your real output from upload and list here)
```

## Error Handling

| Situation | Result |
|---|---|
| No bucket name given | Clear message and exit |
| Local file missing | "Local file not found" |
| Bucket or file missing (404) | "bucket or file not found" |
| Bucket name taken (409) | "already taken" message |
| Permission denied (403) | Permission message |
| Not signed in | Authentication instructions |

## Security

No credentials are stored in the code. The tool uses Application Default Credentials, and the bucket name is read from an environment variable.

## What I Learned

- (add one or two real lessons from building this)

## Future Improvements

- Upload entire folders
- Generate signed URLs for temporary sharing
- Add unit tests with mocked storage calls
