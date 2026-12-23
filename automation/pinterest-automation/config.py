"""Credential + token storage for Pinterest automation. Mirrors etsy-automation/config.py."""
import json
import os

CONFIG_DIR = os.path.expanduser("~/.config/pinterest-automation")
ENV_FILE = os.path.join(CONFIG_DIR, "env")            # KEY=VALUE, mode 600
TOKENS_FILE = os.path.join(CONFIG_DIR, "tokens.json")  # mode 600
APPROVAL_FLAG = os.path.join(CONFIG_DIR, "standard_approved")  # touch when Standard access granted


def _ensure_dir():
    os.makedirs(CONFIG_DIR, exist_ok=True)
    os.chmod(CONFIG_DIR, 0o700)


def load_env():
    _ensure_dir()
    env = {}
    if os.path.exists(ENV_FILE):
        with open(ENV_FILE) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    env[k.strip()] = v.strip()
    return env


def _write_private_file(path, writer):
    """Write a credential file with 0600 permissions from creation onward."""
    _ensure_dir()
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        with os.fdopen(fd, "w") as f:
            writer(f)
    except Exception:
        # Do not leave a partially written credential file behind.
        try:
            os.unlink(path)
        except FileNotFoundError:
            pass
        raise
    os.chmod(path, 0o600)


def save_env(env):
    def _write(f):
        for k, v in env.items():
            f.write(f"{k}={v}\n")

    _write_private_file(ENV_FILE, _write)


def load_tokens():
    if not os.path.exists(TOKENS_FILE):
        return None
    with open(TOKENS_FILE) as f:
        return json.load(f)


def save_tokens(tokens):
    def _write(f):
        json.dump(tokens, f, indent=1)

    _write_private_file(TOKENS_FILE, _write)


def is_standard_approved():
    return os.path.exists(APPROVAL_FLAG)
