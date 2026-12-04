"""Configuration and filesystem boundaries for shared arithmetic research access."""

from dataclasses import dataclass
from ipaddress import ip_address
import os
from pathlib import Path
import stat
import tomllib
from urllib.parse import urlsplit

DEFAULT_API_URL = "http://127.0.0.1:8764"


def boolean(value):
    if type(value) is bool:
        return value
    if isinstance(value, str):
        if value.lower() in {"true", "1"}:
            return True
        if value.lower() in {"false", "0"}:
            return False
    raise ValueError("expected true, false, 1 or 0")


def inside(path, directory):
    return path == directory or directory in path.parents


def plain_file(path):
    """Inspect a regular file without following links or Windows reparse points."""
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise ValueError(f"{path.name} is not a regular, unlinked file")
    return info


def state_subdirectory(config, name):
    path = config.state_dir / name
    message = "operational storage must be a separate directory free of links"
    if inside(path, config.data_dir):
        raise ValueError(message)
    for directory in (*reversed(path.parents), path):
        try:
            info = directory.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError(message)
    return path


def api_address(url):
    if not isinstance(url, str) or any(ord(c) <= 32 or ord(c) == 127 for c in url):
        raise ValueError("expected an HTTP or HTTPS API origin")
    address = urlsplit(url)
    if (address.scheme not in {"http", "https"} or not address.hostname or address.username is not None
            or address.path not in {"", "/"} or "?" in url or "#" in url
            or address.port == 0 or "\\" in url):
        raise ValueError("expected an HTTP or HTTPS API origin without credentials, path or query")
    return address


def bind_address(host, *, allow_non_loopback=False):
    try:
        address = ip_address("127.0.0.1" if host == "localhost" else host)
    except ValueError:
        raise ValueError("bind host must be localhost or a numeric IP address") from None
    if not address.is_loopback and not allow_non_loopback:
        raise ValueError("non-loopback binding requires --allow-non-loopback")
    return address


@dataclass(frozen=True)
class Config:
    data_dir: Path
    state_dir: Path
    api_url: str = DEFAULT_API_URL
    use_api: bool = False
    allow_requests: bool = False

    @classmethod
    def load(cls, *, data_dir=None, state_dir=None, api_url=None, config_file=None, allow_requests=None,
             environ=None):
        env = os.environ if environ is None else environ
        home = Path.home()
        config_home = Path(env.get("XDG_CONFIG_HOME") or home / ".config")
        state_home = Path(env.get("XDG_STATE_HOME") or home / ".local/state")
        explicit_file = config_file or env.get("ARITHMETIC_ENGINE_CONFIG")
        path = Path(explicit_file or config_home / "arithmetic-research-engine/config.toml").expanduser().resolve()
        try:
            with path.open("rb") as handle:
                settings = tomllib.load(handle)
        except FileNotFoundError:
            if explicit_file:
                raise
            settings = {}
        if settings.keys() - {"data_dir", "state_dir", "api_url"}:
            raise ValueError("config.toml accepts only data_dir, state_dir and api_url")

        def select(key, flag, default):
            value = flag if flag is not None else env.get(f"ARITHMETIC_ENGINE_{key.upper()}")
            if value is not None:
                return value
            if key not in settings:
                return default
            value = settings[key]
            if not isinstance(value, str) or not value:
                raise ValueError(f"{key} must be a nonempty string")
            return path.parent / Path(value).expanduser() if key.endswith("_dir") else value

        def directory(value):
            if not value or ".." in Path(value).parts:
                raise ValueError("configured directories must be nonempty and free of parent traversal")
            return Path(value).expanduser().resolve()

        data = directory(select("data_dir", data_dir, home / "NormalitySearch"))
        state = directory(select("state_dir", state_dir, state_home / "arithmetic-research-engine"))
        target = select("api_url", api_url, None)
        if target is not None:
            api_address(target)
        if inside(state, data):
            raise ValueError("operational state must be outside the permanent data directory")
        permitted = allow_requests if allow_requests is not None else env.get("ARITHMETIC_ENGINE_ALLOW_REQUESTS", "0")
        return cls(data, state, (target or DEFAULT_API_URL).rstrip("/"), target is not None, boolean(permitted))
