#!/usr/bin/env python3
"""jsonpick - Pick specific keys from JSON. Zero deps."""
import sys,json
def main():
    if len(sys.argv)<2:print('Usage: jsonpick.py key1 key2 ... [file]');sys.exit(1)
    keys=[];fn=None
    for a in sys.argv[1:]:
        if a.endswith('.json'):fn=a
        else:keys.append(a)
    src=open(fn) if fn else sys.stdin
    data=json.load(src)
    if isinstance(data,list):
        print(json.dumps([{k:item.get(k) for k in keys} for item in data],indent=2))
    elif isinstance(data,dict):
        print(json.dumps({k:data.get(k) for k in keys},indent=2))
if __name__=='__main__':main()
