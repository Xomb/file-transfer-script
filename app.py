import subprocess
import socket
import os

# --- CONFIGURATION ---
# Location of files on this machine that need to be transferred to the destination machine
SOURCE_PATH = "/Users/teddy/Documents/reports/"
LOCAL_USER = "teddy"  # replace with username on the destination machine
# replace with the IP address of the destination machine. CURENTLY ON THE SAME NETWORK(macbookpro)
LOCAL_IP = "192.168.1.14"
# replace with the desired path on the destination machine
DESTINATION_PATH = "/Users/teddy/Desktop/"
# ----------------------


def push_data():
    # used to get the origin machine name
    host_name = socket.gethostname()

    # defining the remote destination path
    remote_destination = f"{LOCAL_USER}@{LOCAL_IP}:{DESTINATION_PATH}/{host_name}/"

    # get the list of files in the source path
    print(f"Fetching files to transfer from {SOURCE_PATH}...")

    # use rsync to transfer the file. currently set up to use rsync installed via homebrew for macOS
    try:
        cmd = [
            "rsync", "-avz", "--mkpath", "--rsync-path=/opt/homebrew/bin/rsync",
            SOURCE_PATH,
            remote_destination
        ]

        subprocess.run(cmd, check=True)
        print(f"File transfer SUCCESSFUL from {host_name} job location.")
    except subprocess.CalledProcessError as e:
        print(f"File transfer failed: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    push_data()
