import pybullet as p
import pybullet_data
import time

from controllers.drive_controller import DriveController

p.connect(p.GUI)

p.setAdditionalSearchPath(pybullet_data.getDataPath())

p.setGravity(0,0,-9.81)

plane = p.loadURDF("plane.urdf")

husky = p.loadURDF("husky/husky.urdf")

controller = DriveController(husky)

controller.stop()
#controller.turn_left(5)
#controller.turn_right(5)
#controller.backward(5)

while True:

    p.stepSimulation()

    time.sleep(1/240)