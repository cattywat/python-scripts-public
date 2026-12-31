def project(camPos, camRot, pointPos):
    return (pointPos[0]-camPos[0]+500,pointPos[1]-camPos[1]+500)

def bulkProject(camPos,camRot,points):
    newPoints = []
    for point in points:
        newPoints.append(project(camPos,camRot,point))
    return newPoints