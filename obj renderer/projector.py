from math import atan2, sqrt, sin, cos

def project(camPos, camRot, pointPos):
    position = pointPos
    #XYZ
    position = (position[0] - camPos[0], position[1] - camPos[1], position[2] - camPos[2])
    #Yaw
    angle = atan2(position[2],position[0])
    magnitude = sqrt(position[0]**2+position[2]**2)
    position = (magnitude*cos(angle+camRot[0]), position[1], magnitude*sin(angle+camRot[0]))
    #Pitch
    angle = atan2(position[1],position[2])
    magnitude = sqrt(position[1]**2+position[2]**2)
    position = (position[0], magnitude*sin(angle+camRot[1]), magnitude*cos(angle+camRot[1]))
    #Roll
    angle = atan2(position[0],position[1])
    magnitude = sqrt(position[0]**2+position[2]**2)
    position = (magnitude*sin(angle+camRot[2]), magnitude*cos(angle+camRot[2]), position[2])
    if(position[2]>=1):
        #visible
        return (position[0]/position[2],position[1]/position[2])
    else:
        #not visible
        #return (position[0]+500,position[1]+500)
        return

def bulkProject(camPos,camRot,points):
    newPoints = []
    for point in points:
        if (project(camPos,camRot,point)):
            newPoints.append(project(camPos,camRot,point))
    return newPoints