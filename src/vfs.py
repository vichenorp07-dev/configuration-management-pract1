"""JSON virtual filesystem with binary data encoded in base64."""
import base64
import json
import posixpath


def normalize(path, cwd='/'):
    """Resolve absolute and relative paths without leaving the VFS."""
    return '/' + posixpath.normpath(posixpath.join(cwd, path)).lstrip('/')


def load(path):
    """Load and validate a flat map of absolute virtual paths."""
    raw = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(raw, dict) or raw.get('/') is not None or '/' not in raw:
        raise ValueError('VFS must contain root directory')
    result = {}
    for name, value in raw.items():
        if not name.startswith('/') or normalize(name) != name:
            raise ValueError('invalid VFS path')
        if value is not None and not isinstance(value, str):
            raise ValueError('invalid VFS file content')
        result[name] = None if value is None else base64.b64decode(
            value, validate=True)
    for name in result:
        parent = posixpath.dirname(name)
        if name != '/' and result.get(parent, False) is not None:
            raise ValueError('missing parent directory: ' + name)
    return result


def reset(path):
    """Replace the configured physical JSON with an empty root."""
    path.write_text('{" /": null}'.replace(' /', '/') + '\n',
                    encoding='utf-8')
    return {'/': None}
