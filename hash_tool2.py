import argparse, hashlib, sys, os

ALGOS = ["md5", "sha1", "sha224", "sha256", "sha384", "sha512", "sha3_256", "sha3_512", "blake2b", "blake2s"]

def hash_data(data, algo="sha256"):
    h = hashlib.new(algo)
    h.update(data)
    return h.hexdigest()

def hash_file(path, algo="sha256", chunk=8192):
    h = hashlib.new(algo)
    with open(path, "rb") as f:
        while True:
            data = f.read(chunk)
            if not data: break
            h.update(data)
    return h.hexdigest()

def main():
    p = argparse.ArgumentParser(description="Hash calculator")
    p.add_argument("input", nargs="?", help="Text or file path")
    p.add_argument("-a", "--algo", default="sha256", choices=ALGOS)
    p.add_argument("-f", "--file", action="store_true")
    p.add_argument("--all", action="store_true", help="Show all algorithms")
    p.add_argument("--verify", help="Expected hash to verify against")
    args = p.parse_args()
    if args.file and args.input:
        if args.all:
            for algo in ALGOS:
                print(f"{algo:>10}: {hash_file(args.input, algo)}")
        else:
            h = hash_file(args.input, args.algo)
            print(h)
            if args.verify:
                print("✅ Match" if h == args.verify.lower() else "❌ Mismatch")
    elif args.input:
        data = args.input.encode()
        if args.all:
            for algo in ALGOS:
                print(f"{algo:>10}: {hash_data(data, algo)}")
        else:
            print(hash_data(data, args.algo))
    else:
        data = sys.stdin.buffer.read()
        print(hash_data(data, args.algo))

if __name__ == "__main__":
    main()
