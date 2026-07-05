import pybullet as p
import pybullet_data
import time

# Connect to the simulator
p.connect(p.GUI)

# Tell PyBullet where to find built-in models
p.setAdditionalSearchPath(pybullet_data.getDataPath())

# Set gravity
p.setGravity(0, 0, -9.81)

# Load the ground and Husky
plane = p.loadURDF("plane.urdf")
husky = p.loadURDF("husky/husky.urdf")

# Find wheel joints
wheel_joints = []

for i in range(p.getNumJoints(husky)):
    joint_name = p.getJointInfo(husky, i)[1].decode("utf-8")

    if "wheel" in joint_name:
        wheel_joints.append(i)

print("Wheel Joints:", wheel_joints)

# Function to set wheel speed
def set_wheel_speed(speed):
    for wheel in wheel_joints:
        p.setJointMotorControl2(
            bodyUniqueId=husky,
            jointIndex=wheel,
            controlMode=p.VELOCITY_CONTROL,
            targetVelocity=speed,
            force=100
        )

# Drive forward
set_wheel_speed(8)

# Simulation loop
while True:
    p.stepSimulation()
    time.sleep(1/240)