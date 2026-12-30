from tkinter import filedialog

filepath = filedialog.askopenfilename(filetypes=[('Object Files','obj')])

file = open(filepath,'r')

points = []
faces = []
for line in file:
    if (line[0] == '#' or len(line.split())==0):
        continue
    if (line.split()[0] == 'v'):
        points.append(line.split()[1:])
        continue
    if (line.split()[0] == 'f'):
        temp = []
        for vertex in line.split()[1:]:
            if(vertex > 0):
                temp.append(points[vertex-1])
            elif(vertex < 0):
                temp.append(points[vertex])
        faces.append(temp)
print(points)
print(faces)