import pybullet as p
import pybullet_data
import time

p.connect(p.GUI)

p.setAdditionalSearchPath(pybullet_data.getDataPath())

p.setGravity(0, 0, -9.81)

plane = p.loadURDF("plane.urdf")
husky = p.loadURDF("husky/husky.urdf")

num_joints = p.getNumJoints(husky)

print(f"Total Joints : {num_joints}")

print("-" * 50)

for i in range(num_joints):

    joint = p.getJointInfo(husky, i)

    print(f"Joint Index : {joint[0]}")
    print(f"Joint Name  : {joint[1].decode('utf-8')}")
    print(f"Joint Type  : {joint[2]}")
    print("-" * 50)

while True:
    p.stepSimulation()
    time.sleep(1/240)