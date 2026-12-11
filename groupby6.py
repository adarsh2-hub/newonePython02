from itertools import groupby
files=["image1.jpg",
       "image2.jpg",
       "document1.pdf",
       "document2.pdf",
       "video1.mp4",
       "video2.mp4"
       ]
files.sort(key=lambda file:file.split(".")[-1])
for extension,group in groupby(files,key=lambda file:file.split(".")[-1]):
    print(extension+":",list(group))