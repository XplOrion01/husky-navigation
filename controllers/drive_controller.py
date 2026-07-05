import pybullet as p


class DriveController:

    def __init__(self, robot_id):
        self.robot_id = robot_id

        self.left_wheels = []
        self.right_wheels = []

        self.find_wheels()

    def find_wheels(self):
        num_joints = p.getNumJoints(self.robot_id)

        for i in range(num_joints):
            name = p.getJointInfo(self.robot_id, i)[1].decode()

            if "left_wheel" in name:
                self.left_wheels.append(i)

            elif "right_wheel" in name:
                self.right_wheels.append(i)

        print("Left Wheels :", self.left_wheels)
        print("Right Wheels:", self.right_wheels)

    def drive(self, left_speed, right_speed):

        for wheel in self.left_wheels:
            p.setJointMotorControl2(
                bodyUniqueId=self.robot_id,
                jointIndex=wheel,
                controlMode=p.VELOCITY_CONTROL,
                targetVelocity=left_speed,
                force=100
            )

        for wheel in self.right_wheels:
            p.setJointMotorControl2(
                bodyUniqueId=self.robot_id,
                jointIndex=wheel,
                controlMode=p.VELOCITY_CONTROL,
                targetVelocity=right_speed,
                force=100
            )

    def forward(self, speed=8):
        self.drive(speed, speed)

    def backward(self, speed=8):
        self.drive(-speed, -speed)

    def turn_left(self, speed=5):
        self.drive(speed, -speed)

    def turn_right(self, speed=5):
        self.drive(-speed, speed)

    def stop(self):
        self.drive(0, 0)