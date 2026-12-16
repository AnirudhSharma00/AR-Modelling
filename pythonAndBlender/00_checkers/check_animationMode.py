import bpy

for prop in bpy.ops.export_scene.gltf.get_rna_type().properties:

    if "animation" in prop.identifier or "nla" in prop.identifier:
        print(prop.identifier)


prop = bpy.ops.export_scene.gltf.get_rna_type().properties[
    "export_animation_mode"
]

print("Property type:", prop.type)
print("Description:", prop.description)
print("Default value:", prop.default)