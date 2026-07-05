import pybullet as p


class DriveController:

    def __init__(self, robot_id):

        self.robot_id = robot_id

        self.wheel_joints = []

        self.find_wheels()


    def find_wheels(self):

        num_joints = p.getNumJoints(self.robot_id)

        for i in range(num_joints):

            name = p.getJointInfo(self.robot_id, i)[1].decode()

            if "wheel" in name:

                self.wheel_joints.append(i)

        print("Wheel Joints:", self.wheel_joints)


    def set_speed(self, speed):

        for wheel in self.wheel_joints:

            p.setJointMotorControl2(
                bodyUniqueId=self.robot_id,
                jointIndex=wheel,
                controlMode=p.VELOCITY_CONTROL,
                targetVelocity=speed,
                force=100
            )


    def stop(self):

        self.set_speed(0)