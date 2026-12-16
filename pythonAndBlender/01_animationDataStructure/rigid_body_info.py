import numpy as np

from temporal_info import Temporal_Info

time = Temporal_Info["Time"]

F = len(time)

t = time - time[0]

#-----Artificial Body Data-------
# -------- Body 1: Translation --------

Position_1 = np.zeros((3, F))

Position_1[0, :] = -2.0 + 1.0 * t
Position_1[1, :] = 0.0
Position_1[2, :] = 0.5


Velocity_1 = np.zeros((3, F))

Velocity_1[0, :] = 1.0


Acceleration_1 = np.zeros((3, F))


Orientation_Matrix_1 = np.repeat(
    np.eye(3)[:, :, np.newaxis],
    F,
    axis=2
)


Angular_Velocity_1 = np.zeros((3, F))

Angular_Acceleration_1 = np.zeros((3, F))


Mass_1 = 2.0

#-------Artificial Body Data-------
# -------- Body 2: Rotation --------

Position_2 = np.zeros((3, F))

Position_2[0, :] = 0.0
Position_2[1, :] = 2.0
Position_2[2, :] = 0.5


Velocity_2 = np.zeros((3, F))

Acceleration_2 = np.zeros((3, F))


Orientation_Matrix_2 = np.zeros((3, 3, F))

omega = np.pi / 2.0

for f in range(F):

    theta = omega * t[f]

    Orientation_Matrix_2[:, :, f] = np.array([

        [np.cos(theta), -np.sin(theta), 0],

        [np.sin(theta),  np.cos(theta), 0],

        [0,              0,             1]

    ])


Angular_Velocity_2 = np.zeros((3, F))

Angular_Velocity_2[2, :] = omega


Angular_Acceleration_2 = np.zeros((3, F))


Mass_2 = 2.0


Rigid_Bodies = {

    "Description": "Kinematic and physical properties of rigid bodies",

    "Body_1": {

        "Name": "cube1",

        "Position": Position_1,

        "Velocity": Velocity_1,

        "Acceleration": Acceleration_1,

        "Orientation_Matrix": Orientation_Matrix_1,

        "Angular_Velocity": Angular_Velocity_1,

        "Angular_Acceleration": Angular_Acceleration_1,

        "Mass": Mass_1

    },

    "Body_2": {

        "Name": "cube2",

        "Position": Position_2,

        "Velocity": Velocity_2,

        "Acceleration": Acceleration_2,

        "Orientation_Matrix": Orientation_Matrix_2,

        "Angular_Velocity": Angular_Velocity_2,

        "Angular_Acceleration": Angular_Acceleration_2,

        "Mass": Mass_2

    }
}