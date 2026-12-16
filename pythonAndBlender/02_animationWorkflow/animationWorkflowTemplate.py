import numpy as np

# ---------------------------
# Temporal information
# ---------------------------

fps = 30
duration = 4.0

F = int(duration * fps) + 1

time_values = np.linspace(0, duration, F)

# ---------------------------
# Rigid body transformations
# ---------------------------

T1 = np.zeros((4, 4, F))

for f in range(F):

    t = time_values[f]

    # Translation
    x = -2.0 + 1.0 * t

    # Rotation around Z
    theta = np.pi / 4 * t

    c = np.cos(theta)
    s = np.sin(theta)

    # Homogeneous transformation matrix
    T1[:, :, f] = np.array([

        [c, -s, 0, x],
        [s,  c, 0, 0],
        [0,  0, 1, 0.5],
        [0,  0, 0, 1]

    ])

# ---------------------------
# Animation data structure
# ---------------------------

animation = {

    "info": {
        "name": "Rigid Body Test",
        "version": "0.1",
        "length_unit": "m",
        "time_unit": "s"
    },

    "time": {
        "values": time_values,
        "fps": fps
    },

    "rigid_bodies": {

        "body_1": {

            "object_name": "cube1",

            "homogeneous_matrix": T1

        }
    }
}