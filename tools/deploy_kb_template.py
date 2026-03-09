import paramiko
import os
import argparse
import sys

# Usage: python3 deploy_kb.py --host <IP> --user <USER> --key <KEY_PATH> --local <LOCAL_FILE>

def deploy_knowledge_base(host, user, key_path, local_file, remote_path="/root/.openclaw/workspace"):
    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        
        print(f"Connecting to {host}...")
        try:
            if key_path:
                ssh.connect(host, username=user, key_filename=key_path)
            else:
                # Fallback or prompt for password (not implemented here for simplicity)
                print("No key provided, please use --key")
                return
        except Exception as e:
            print(f"Connection failed: {e}")
            return

        print("--- Uploading Knowledge Base to Server ---")
        sftp = ssh.open_sftp()
        
        if not os.path.exists(local_file):
            print(f"Local file not found: {local_file}")
            return

        filename = os.path.basename(local_file)
        remote_file = os.path.join(remote_path, filename).replace("\\", "/")
        
        # Ensure remote directory exists
        ssh.exec_command(f"mkdir -p {remote_path}")
        
        sftp.put(local_file, remote_file)
        print(f"Uploaded to {remote_file}")
        
        sftp.close()
        ssh.close()
        print("Success!")

    except Exception as e:
        print(f"Error during deployment: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Deploy Knowledge Base to OpenClaw Server")
    parser.add_argument("--host", required=True, help="Server IP address")
    parser.add_argument("--user", default="root", help="SSH Username")
    parser.add_argument("--key", required=True, help="Path to SSH private key")
    parser.add_argument("--local", required=True, help="Path to local Knowledge Base file")
    
    args = parser.parse_args()
    
    deploy_knowledge_base(args.host, args.user, args.key, args.local)
