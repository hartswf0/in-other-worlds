"""Split a prompt's core (everything before its source register) into headed sections of blocks.
A block is a paragraph, a list item or a table/code fence. Standard library only."""
import re

def core_text(text, stop_patterns):
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if any(re.match(p, l) for p in stop_patterns):
            return '\n'.join(lines[:i])
    return text

def sections(text):
    out = [{'heading': '(top)', 'level': 1, 'blocks': []}]
    buf, fence = [], False
    def flush():
        if buf:
            out[-1]['blocks'].append('\n'.join(buf).strip())
            buf.clear()
    for line in text.splitlines():
        if line.startswith('~~~') or line.startswith('```'):
            buf.append(line)
            if fence: fence = False; flush()
            else: fence = True
            continue
        if fence:
            buf.append(line); continue
        m = re.match(r'^(#{1,3})\s+(.*)', line)
        if m:
            flush()
            if len(m.group(1)) == 1 and out[-1]['heading'] == '(top)' and not out[-1]['blocks']:
                out[-1]['title'] = m.group(2).strip()
                continue
            out.append({'heading': m.group(2).strip(), 'level': len(m.group(1)), 'blocks': []})
            continue
        if not line.strip():
            flush(); continue
        if re.match(r'^\s*([*-]|\d+\.)\s', line) and buf and not buf[0].startswith('|'):
            flush()
        buf.append(line)
    flush()
    return out

def plain(md):
    """Markdown to speakable text."""
    t = re.sub(r'~~~.*?~~~|```.*?```', ' (code block omitted) ', md, flags=re.S)
    t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)
    t = re.sub(r'https?://\S+', '', t)
    t = re.sub(r'^\|?[-| :]+\|?$', '', t, flags=re.M)
    t = t.replace('|', ', ')
    t = re.sub(r'[*_`#>]+', '', t)
    t = re.sub(r'^\s*([-•]|\d+\.)\s+', '', t, flags=re.M)
    t = re.sub(r'\s+', ' ', t)
    return t.strip()
