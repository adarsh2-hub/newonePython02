import argparse
parser=argparse.ArgumentParser()
parser.add_argument("--marks",type=int,required=True)
args=parser.parse_args()
print("Student Marks:",args.marks)