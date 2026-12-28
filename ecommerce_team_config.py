"""Validate example local Claude Code configuration files."""
import json
from pathlib import Path

def validate(base=Path('.')):
    path=base/'.claude'/'settings.json'
    data=json.loads(path.read_text())
    assert isinstance(data.get('permissions',{}).get('allow',[]),list)
    assert (base/'CLAUDE.md').exists()
    assert (base/'.claude'/'commands'/'review.md').exists()
    assert (base/'.claude'/'skills'/'context.md').exists()
    print('OK: demo configuration structure validated')
if __name__=='__main__':validate()
