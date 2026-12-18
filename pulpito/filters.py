import jinja2.filters
import json
import re
from datetime import datetime
import pytz
import tzlocal
import yaml
from markupsafe import Markup, escape


local_tz = tzlocal.get_localzone()


def tojson_filter(obj, **kwargs):
    return jinja2.Markup(json.dumps(obj, **kwargs))


def brief_filter(obj, **kwargs):
    if obj in (None, 'None'):
        return ''
    return obj


def utc_stamp_to_local(stamp, format='%Y-%m-%d %H:%M:%S'):
    if not stamp:
        return ''
    utc_dt_naive = datetime.strptime(stamp, format)
    utc_dt_aware = pytz.utc.localize(utc_dt_naive)
    local_dt = utc_dt_aware.astimezone(local_tz)
    return local_dt.strftime(format)


class _BlockDumper(yaml.SafeDumper):
    pass


def _represent_str(dumper, data):
    # Show multi-line strings as literal blocks instead of escaped scalars
    style = '|' if '\n' in data else None
    return dumper.represent_scalar('tag:yaml.org,2002:str', data, style=style)


_BlockDumper.add_representer(str, _represent_str)

# indent and list dashes, key, then the colon that ends the key
_yaml_key_re = re.compile(r'^(\s*(?:- )*)([^\s#-][^:]*?):(?= |$)')
_yaml_block_re = re.compile(r':\s[|>][+-]?\d*$')


def yaml_filter(obj):
    """
    Dump obj as YAML with sorted keys, with each key wrapped in a span so it
    can be colored. The result is escaped and safe to put in a <pre>.
    """
    text = yaml.dump(obj, Dumper=_BlockDumper, default_flow_style=False,
                     sort_keys=True, width=4096)
    lines = []
    block_indent = None
    for line in text.splitlines():
        indent = len(line) - len(line.lstrip(' '))
        if block_indent is not None and (not line.strip()
                                         or indent > block_indent):
            # inside a block scalar: content, not keys
            lines.append(str(escape(line)))
            continue
        block_indent = None
        match = _yaml_key_re.match(line)
        if not match:
            lines.append(str(escape(line)))
            continue
        if _yaml_block_re.search(line):
            block_indent = indent
        lines.append('%s<span class="yaml-key">%s</span>%s' % (
            match.group(1),
            escape(match.group(2)),
            escape(line[match.end(2):]),
        ))
    return Markup('\n'.join(lines))


def setup_filters():
    jinja2.filters.FILTERS['localtime'] = utc_stamp_to_local
    if 'tojson' not in jinja2.filters.FILTERS:
        jinja2.filters.FILTERS['tojson'] = tojson_filter
    if 'brief' not in jinja2.filters.FILTERS:
        jinja2.filters.FILTERS['brief'] = brief_filter
    jinja2.filters.FILTERS['yaml'] = yaml_filter
    return True
