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
$ python gcs_tool.py create-bucket
Created bucket gs://your-project-id-gcs-demo in US-CENTRAL1

$ python gcs_tool.py upload sample-files/hello.txt
Uploaded sample-files/hello.txt to gs://your-project-id-gcs-demo/hello.txt

$ python gcs_tool.py list
Files in gs://your-project-id-gcs-demo:
Name                            Size (bytes)  Updated
------------------------------------------------------------------
hello.txt                                 33  2026-12-27 23:46

Total: 1 file(s)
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

- **Selecting the right Google Cloud project:** Cloud Shell had no project set, and my account had several projects named "My First Project". I learned to list them with `gcloud projects list`, check which had billing enabled, and set it with `gcloud config set project`.
- **Billing and buckets:** a Cloud Storage bucket needs a project with billing enabled, so checking billing first saved time.
- **Authentication without keys:** the tool uses Application Default Credentials, which Cloud Shell provides automatically, so no credentials are stored in the code or the repo.
- **The Cloud Storage client library:** I learned how buckets and blobs (objects) work, and how to create a bucket, upload, list, download, and delete files with `google-cloud-storage`.
- **Environment variables in the shell:** the bucket name comes from `GCS_BUCKET_NAME`. When I ran a cleanup command before setting the variable, the command was missing a bucket name, which taught me to run `echo $GCS_BUCKET_NAME` before destructive commands.
- **Command-line design and error handling:** I built subcommands with `argparse` and handled cloud errors (not found, name conflict, permission denied, not authenticated) with one-line messages instead of tracebacks.

## Future Improvements

- Upload entire folders
- Generate signed URLs for temporary sharing
- Add unit tests with mocked storage calls
