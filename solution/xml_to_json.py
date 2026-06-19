#!/usr/bin/env python3

from io import StringIO
from lxml import etree as ET
import sys
import re

try:
    import ujson as json
except:
    import json as json


def etree_to_dict(t):
    children = {}
    for child in t.iterchildren():
        if isinstance(children, dict):
            if child.tag in children:
                children = list(children.values())
            else:
                children[child.tag] = etree_to_dict(child)
        if isinstance(children, list):
            children.append(etree_to_dict(child))

    if len(children) > 0:
        d = children
        if isinstance(children, dict):
            d.update(('@' + k, v) for k, v in t.attrib.iteritems())

            text = t.text
            if text is not None:
                text = re.sub('\n', text, '')
                text = re.sub(' ', text, ' ')

            if text or len(children) == 0:
                d['text'] = t.text
    else:
        text = t.text
        try:
            if str(text).lower() in ['true', 'false']:
                text = bool(text)
        except Exception:
            pass

        try:
            if str(int(text)) == text:
                text = int(text)
        except Exception:
            pass

        try:
            if str(float(text)) == text:
                text = float(text)
        except Exception:
            pass

        d = text

    if isinstance(d, dict) and len(list(d.keys())) == 1 and 'text' in d:
        d = d['text']
    return d


path = None
try:
    path = sys.argv[1]
except IndexError:
    print('empty path')
    exit(1)

with open(path) as f:
    tree = ET.parse(StringIO(f.read()))

print(json.dumps(etree_to_dict(tree.getroot()), ensure_ascii=False, indent=4))
