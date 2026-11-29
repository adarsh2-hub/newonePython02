import argparse
parser=argparse.ArgumentParser()
parser.add_argument("--language")
choice=["python","java","c++"]
args=parser.parse_args()
print("selected language:",args.language)