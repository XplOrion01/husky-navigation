import pybullet as p
import pybullet_data
import time

physicsClient = p.connect(p.GUI)

p.setAdditionalSearchPath(pybullet_data.getDataPath())

p.setGravity(0, 0, -9.81)

planeId = p.loadURDF("plane.urdf")

huskyId = p.loadURDF("husky/husky.urdf")

while True:
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()