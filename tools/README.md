# OpenClaw Deployment Tools

Here you can find useful scripts for managing OpenClaw deployments across multiple servers.

## Scripts

### `deploy_kb_template.py`

A generic script to deploy your local Knowledge Base markdown file to an OpenClaw server.

**Usage:**

```bash
python deploy_kb_template.py --host 81.70.53.39 --user root --key /path/to/id_rsa --local ./YAOXIEHANG_DEPLOYMENT_GUIDE.md
```

**Features:**
- Uses SSH key authentication.
- Creates remote directory if it doesn't exist.
- Uploads file to `/root/.openclaw/workspace` (default) or specified path.

## Requirements

- Python 3.x
- `paramiko` library (`pip install paramiko`)
