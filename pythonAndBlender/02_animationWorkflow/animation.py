import bpy
from mathutils import Matrix

def init_rigid_bodies(rigid_bodies):

    body_objects = {}

    for body_id, body in rigid_bodies.items():

        #get the object name from DS
        object_name = body["name"]
        #get the blender object
        obj = bpy.data.objects.get(object_name)

        if obj is None:
            raise ValueError(
                f"Object '{object_name}' not found in the model"
            )

        #define quaternion
        obj.rotation_mode = "QUATERNION"

        #store object reference
        body_objects[body_id] = obj

    return body_objects


def update_rigid_bodies(rigid_bodies, body_objects, f, frame):

    for body_id, body in rigid_bodies.items():

        #retrieve blender object
        obj = body_objects[body_id]

        #retrieve Transformation matrix
        T = body["homogeneous_matrix"]

        #Extract body state from transformation matrix
        T_current = T[:, :, f]

        #Apply transformation to the blender object
        obj.matrix_world = Matrix(T_current.tolist())

        #insert keyframe
        obj.keyframe_insert(
            data_path = "location",
            frame = frame
        )

        obj.keyframe_insert(
            data_path = "rotation_quaternion",
            frame = frame
        )

