from tkinter import filedialog

def parse(filepath):
    file = open(filepath,'r')

    points = []
    faces = []
    for line in file:
        if (line[0] == '#' or len(line.split())==0):
            continue
        if (line.split()[0] == 'v'):
            points.append(list(map(float,line.split()[1:])))
            continue
        if (line.split()[0] == 'f'):
            temp = []
            for vertex in line.split()[1:]:
                vertex = int(vertex.split('/')[0])
                if(vertex > 0):
                    temp.append(points[vertex-1])
                elif(vertex < 0):
                    temp.append(points[vertex])
            faces.append(temp)
    return points, faces

if (__name__ == "__main__"):
    filepath = filedialog.askopenfilename(filetypes=[('Object Files','obj')])
    print(parse(filepath))