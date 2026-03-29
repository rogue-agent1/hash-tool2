#!/usr/bin/env python3
"""hash_tool2 - String hasher."""
import sys,argparse,json,hashlib
def main():
    p=argparse.ArgumentParser(description="String hasher")
    p.add_argument("text");p.add_argument("-a","--algorithms",nargs="+",default=["md5","sha1","sha256","sha512"])
    args=p.parse_args()
    hashes={a:hashlib.new(a,args.text.encode()).hexdigest() for a in args.algorithms}
    print(json.dumps({"input":args.text,"hashes":hashes},indent=2))
if __name__=="__main__":main()
