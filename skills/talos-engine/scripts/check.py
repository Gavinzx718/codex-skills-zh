"""Read-only checks for Talos on Windows. Does not start the launcher or read credentials."""
import json, os, platform, sys
from pathlib import Path

def probe(project=None):
    local = os.getenv('LOCALAPPDATA')
    launcher = Path(local) / 'Argus' / 'launcher' / 'argus-hub.exe' if local else None
    out = dict(system=platform.system(), machine=platform.machine(),
               launcher_present=bool(launcher and launcher.is_file()))
    if project is None:
        return out
    root = Path(project)
    out['folder_exists'] = root.is_dir()
    out['argus_directory'] = (root / '.argus').is_dir()
    out['agent_log_exists'] = (root / '.argus/logs/argus-agent.log').is_file()
    out['connection_files'] = {}
    for rel in ('.mcp.json', '.codex/config.toml'):
        path = root / rel
        flag = 'absent'
        if path.is_file():
            try:
                data = path.read_text(encoding='utf-8-sig')
                if rel.endswith('.json'):
                    section = json.loads(data).get('mcpServers', {})
                else:
                    import tomllib
                    section = tomllib.loads(data).get('mcp_servers', {})
                flag = 'argus-declared' if 'argus' in section else 'no-argus'
            except (OSError, AttributeError, TypeError, ValueError, ImportError):
                flag = 'unreadable'
        out['connection_files'][rel] = flag
    return out

if __name__ == '__main__':
    print(json.dumps(probe(sys.argv[1] if len(sys.argv)>1 else None)))
