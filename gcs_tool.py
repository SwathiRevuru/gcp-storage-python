#!/usr/bin/env python3
"""Manage files in a Google Cloud Storage bucket from the command line.

Commands:
  create-bucket        create the bucket
  upload FILE          upload a local file
  list                 list files in the bucket
  download NAME        download a file from the bucket
  delete NAME          delete a file from the bucket

The bucket name comes from --bucket or the GCS_BUCKET_NAME environment variable.
Authentication uses Application Default Credentials (automatic in Cloud Shell).
"""

import argparse
import os
import sys

from google.api_core import exceptions
from google.auth.exceptions import DefaultCredentialsError
from google.cloud import storage

LOCATION = "us-central1"


def get_bucket_name(cli_value):
    """Use --bucket if given, otherwise the GCS_BUCKET_NAME environment variable."""
    name = (cli_value or os.environ.get("GCS_BUCKET_NAME", "")).strip()
    if not name:
        raise RuntimeError(
            "No bucket name. Use --bucket NAME or set GCS_BUCKET_NAME."
        )
    return name


def create_bucket(client, bucket_name):
    bucket = client.create_bucket(bucket_name, location=LOCATION)
    print(f"Created bucket gs://{bucket.name} in {bucket.location}")


def upload_file(client, bucket_name, path, object_name=None):
    if not os.path.isfile(path):
        raise RuntimeError(f"Local file not found: {path}")
    object_name = object_name or os.path.basename(path)
    blob = client.bucket(bucket_name).blob(object_name)
    blob.upload_from_filename(path)
    print(f"Uploaded {path} to gs://{bucket_name}/{object_name}")


def list_files(client, bucket_name):
    blobs = list(client.list_blobs(bucket_name))
    if not blobs:
        print(f"gs://{bucket_name} is empty.")
        return
    print(f"Files in gs://{bucket_name}:")
    print(f"{'Name':<30}{'Size (bytes)':>14}  Updated")
    print("-" * 66)
    for blob in blobs:
        updated = blob.updated.strftime("%Y-%m-%d %H:%M") if blob.updated else "-"
        print(f"{blob.name:<30}{blob.size:>14}  {updated}")
    print(f"\nTotal: {len(blobs)} file(s)")


def download_file(client, bucket_name, object_name, dest=None):
    blob = client.bucket(bucket_name).blob(object_name)
    dest = dest or os.path.basename(object_name)
    blob.download_to_filename(dest)
    print(f"Downloaded gs://{bucket_name}/{object_name} to {dest}")


def delete_file(client, bucket_name, object_name):
    client.bucket(bucket_name).blob(object_name).delete()
    print(f"Deleted gs://{bucket_name}/{object_name}")


def build_parser():
    parser = argparse.ArgumentParser(description="Manage files in a Cloud Storage bucket.")
    parser.add_argument("--bucket", help="bucket name (or set GCS_BUCKET_NAME)")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("create-bucket", help="create the bucket")
    up = sub.add_parser("upload", help="upload a local file")
    up.add_argument("file")
    up.add_argument("--name", help="name to use in the bucket")
    sub.add_parser("list", help="list files in the bucket")
    down = sub.add_parser("download", help="download a file")
    down.add_argument("name")
    down.add_argument("--dest", help="local filename to save as")
    rm = sub.add_parser("delete", help="delete a file")
    rm.add_argument("name")
    return parser


def run(args):
    bucket_name = get_bucket_name(args.bucket)
    client = storage.Client()
    if args.command == "create-bucket":
        create_bucket(client, bucket_name)
    elif args.command == "upload":
        upload_file(client, bucket_name, args.file, args.name)
    elif args.command == "list":
        list_files(client, bucket_name)
    elif args.command == "download":
        download_file(client, bucket_name, args.name, args.dest)
    elif args.command == "delete":
        delete_file(client, bucket_name, args.name)


def main():
    args = build_parser().parse_args()
    try:
        run(args)
    except RuntimeError as err:
        print(f"Error: {err}")
        sys.exit(1)
    except DefaultCredentialsError:
        print("Error: not authenticated. Run this in Cloud Shell, or run "
              "'gcloud auth application-default login' on your computer.")
        sys.exit(1)
    except exceptions.NotFound:
        print("Error: bucket or file not found. Check the names.")
        sys.exit(1)
    except exceptions.Conflict:
        print("Error: that bucket name is already taken. Bucket names are global; "
              "try a more unique name.")
        sys.exit(1)
    except exceptions.Forbidden:
        print("Error: permission denied. Check your account has access to this project/bucket.")
        sys.exit(1)


if __name__ == "__main__":
    main()
