import pybullet as p
import pybullet_data
import time

p.connect(p.GUI)

p.setAdditionalSearchPath(pybullet_data.getDataPath())

p.setGravity(0, 0, -9.81)

plane = p.loadURDF("plane.urdf")
husky = p.loadURDF("husky/husky.urdf")

num_joints = p.getNumJoints(husky)

for i in range(num_joints):

    p.setJointMotorControl2(
        bodyUniqueId=husky,
        jointIndex=i,
        controlMode=p.VELOCITY_CONTROL,
        targetVelocity=10,
        force=100
    )

while True:

    p.stepSimulation()

    time.sleep(1/240)