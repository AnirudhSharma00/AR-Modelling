import bpy
import math
from pathlib import Path

from animationDataStructure import animation

from animation import (
    init_rigid_bodies,
    update_rigid_bodies
)

#----------Load Blender Model----------
#get the directory of the current python file
python_dir = Path(__file__).resolve().parent

#blender file path
model_dir = python_dir / "cubes.blend"

#load blnder model
bpy.ops.wm.open_mainfile(filepath=str(model_dir))

# #display objects inside the model
# print(bpy.data.objects.keys()) #retieves object names ["Cube_1", "Cube_2"]

#---------Link with DS-----------
rigid_bodies = animation["rigid_bodies"]

#---------Retrieve Animation Data------------
time_values = animation["time"]["values"]
fps = animation["time"].get("fps", 30)
F = len(time_values)

#---------configure Animation-----------
scene =bpy.context.scene
scene.render.fps = fps
scene.render.fps_base = 1.0

scene.frame_start = 1
scene.frame_end = math.ceil(
    1 + (time_values[-1] - time_values[0]) * fps
)

#--------initialize rigid bodies--------
body_objects = init_rigid_bodies(rigid_bodies)

#--------update rigid bodies----------
for f in range(F):
    
    frame = 1 + (time_values[f] - time_values[0])*fps

    update_rigid_bodies(rigid_bodies, body_objects, f, frame)

#reinitialize frame
scene.frame_set(1)

print("Animation generated successfully")

#--------Save Animation-----------
output_path = python_dir/ "animated_model.blend"

bpy.ops.wm.save_mainfile(filepath=str(output_path))


#------Export the file as GLB--------
glb_path = python_dir / "animatedModel_.glb"

bpy.ops.export_scene.gltf(
    filepath=str(glb_path),
    export_format="GLB",
    export_animations=True,
    export_animation_mode="ACTIVE_ACTIONS",
    export_frame_range=True,
    export_force_sampling=True
)


#--------checker for correctness of code-----------
# for body_id, body in rigid_bodies.items():

#     #get the object name from DS
#     object_name = body["name"]
#     #get the blender object name
#     obj = bpy.data.objects[object_name]

#     print("Body ID: ", body_id)
#     print("Object name: ", obj.name)
#     print("Object location", obj.location)
