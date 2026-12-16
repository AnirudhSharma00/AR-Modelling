import numpy as np

#----------Temporal Data----------

fps = 30
duration = 4

F = int(duration * fps) + 1 # additional 1 to include the initial and final configuration
time_values = np.linspace(0, duration, F)


#----------Initialize Transformation Matrices-----------

T1 = np.repeat(
    np.eye(4)[:, :, np.newaxis],
    F,
    axis=2
)

T2 = T1.copy()

#Defined two transformation matrices as we have two bodies

#-----------Motion-----------

v = 1

#----------Data import/ Calculation----------

w_ = np.pi / 2 # 1 complete rotation in 4 s

for f in range(F):

    t = time_values[f]

    theta = w_ * t
    c = np.cos(theta)
    s = np.sin(theta)

    #define translation
    T1[0:3, 3, f] = [-2.0+t*v, 0, 0.5]

    #define rotation
    T2[0:3, 0:3, f] = np.array([
        [c, -s, 0],
        [s, c, 0],
        [0, 0, 1]
    ])

    T2[0:3, 3, f] = [0, 5, 0.5]



#----------Data import/ Calculation----------

animation = {

    "info" : {
        "name": "Genral Animation Framework",
        "description": "Data structure to handle different geometries and visualize",
        "unit_length": "m",
        "unit_time": "s"
    },

    "time": {
        "fps": 30,
        "values": time_values
    },

    "rigid_bodies": {

        "Body_1":{
            "name": "Cube_1",
            "homogeneous_matrix": T1
        },

        "Body_2": {
            "name": "Cube_2",
            "homogeneous_matrix": T2
        }
    }

}

#---------checker for correctness of code------------
if __name__ == "__main__":
    print("Animation:", animation["info"]["name"])

    print("Number of samples:",
          len(animation["time"]["values"]))

    for body_id, body in animation["rigid_bodies"].items():

        print("\nBody ID:", body_id)
        print("Object name:", body["name"])

        T = body["homogeneous_matrix"]

        print("Matrix shape:", T.shape)
        print("Initial transformation:\n", T[:, :, 0])
        print("Final transformation:\n", T[:, :, -1])