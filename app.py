import subprocess
import os
import socket

# CONFIGURATION
LOCAL_USER = "teddy"
LOCAL_IP = "192.168.1.14"
DESTINATION_PATH = "/Users/teddy/Desktop/"


def push_data():
    # used to get the origin machine name
    origin_name = socket.gethostname()

    # defining the remote destination path
    remote_destination = f"{LOCAL_USER}@{LOCAL_IP}:{DESTINATION_PATH}/{origin_name}/"

    # create a test file with test content and output message to the terminal
    filename = "testfile_script.txt"
    with open(filename, "w") as f:
        f.write(
            f"This is a test file for transfer. We also added the creating of the folder from the origin machine {origin_name}.")

    print(
        f"Attempting to transfer {filename} to Master Machine {DESTINATION_PATH}.")

    # use rsync to transfer the file
    try:
        cmd = [
            "rsync", "-avz", "--mkpath", "--rsync-path=/opt/homebrew/bin/rsync",
            filename,
            remote_destination
        ]

        subprocess.run(cmd, check=True)
        print(f"File transfer SUCCESSFUL from {origin_name} job location.")
    except subprocess.CalledProcessError as e:
        print(f"File transfer failed: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    push_data()
