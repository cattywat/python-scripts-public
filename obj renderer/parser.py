from tkinter import filedialog

def parse(filepath):
    file = open(filepath,'r')

    centre = (0,0,0)
    points = []
    faces = []
    for line in file:
        if (line[0] == '#' or len(line.split())==0):
            continue
        if (line.split()[0] == 'v'):
            points.append(list(map(float,line.split()[1:])))
            centre = (centre[0]+float(line.split()[1]),centre[1]+float(line.split()[2]),centre[2]+float(line.split()[3]))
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
    centre = (centre[0]/len(points),centre[1]/len(points),centre[2]/len(points))
    return centre, points, faces

if (__name__ == "__main__"):
    filepath = filedialog.askopenfilename(filetypes=[('Object Files','obj')])
    print(parse(filepath))