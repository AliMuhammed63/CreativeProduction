"""Blender-native kinetic sculpture or supplied .blend + camera. Run inside Blender."""
import bpy, json, math, sys
from mathutils import Vector
from pathlib import Path
dest=Path(sys.argv[sys.argv.index('--')+1])
d=json.loads((dest/'spec.json').read_text(encoding='utf8')); shot=d['shot']; scene=bpy.context.scene
def aim(obj,point):
    obj.rotation_euler=(Vector(point)-obj.location).to_track_quat('-Z','Y').to_euler()
def material(name,rgb,metal):
    mat=bpy.data.materials.new(name);mat.use_nodes=True
    node=mat.node_tree.nodes.get('Principled BSDF')
    node.inputs['Base Color'].default_value=(*rgb,1);node.inputs['Metallic'].default_value=metal;node.inputs['Roughness'].default_value=.25
    return mat
if not shot.get('source'):
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
    scene.world.color=(.12,.14,.17)
    dark=material('Ceramic',(.035,.075,.085),.55);copper=material('Copper',(.67,.30,.105),.84)
    bpy.ops.mesh.primitive_plane_add(size=120);bpy.context.object.data.materials.append(dark)
    bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=1.63,depth=.20,location=(0,0,.1))
    obj=bpy.context.object;obj.data.materials.append(dark);b=obj.modifiers.new('Bevel','BEVEL');b.width=.07;b.segments=4
    group=bpy.data.objects.new('Orbit',None);scene.collection.objects.link(group);group.location.z=1.62
    for idx,(radius,twist) in enumerate(((1.32,-15),(.96,32),(.61,76))):
        bpy.ops.mesh.primitive_torus_add(major_segments=80,minor_segments=20,major_radius=radius,minor_radius=.1)
        obj=bpy.context.object;obj.parent=group;obj.rotation_euler=(math.radians(68),0,math.radians(twist));obj.data.materials.append(copper if idx!=1 else dark)
        for poly in obj.data.polygons:poly.use_smooth=True
    for f,angle in [(1,-24),(shot['frames'],52)]:
        group.rotation_euler.z=math.radians(angle);group.keyframe_insert(data_path='rotation_euler',frame=f)
    bpy.ops.object.camera_add(location=(3.6,-6.7,3.1));scene.camera=bpy.context.object;scene.camera.data.lens=50;aim(scene.camera,(0,0,1.45))
    for pos,power,size,tint in [((-3,-4,6),950,4,(1,.86,.7)),((2,3,5),1100,3,(.65,.83,1)),((4,-2,2),220,2,(1,.9,.8))]:
        bpy.ops.object.light_add(type='AREA',location=pos);o=bpy.context.object;o.data.energy=power;o.data.size=size;o.data.color=tint;aim(o,(0,0,1))
if not scene.camera:raise ValueError('Missing camera in .blend')
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=shot.get('samples',12);scene.cycles.use_denoising=shot.get('denoise',False)
scene.render.resolution_x=d['width'];scene.render.resolution_y=d['height'];scene.render.resolution_percentage=100
scene.render.fps=d['fps'];scene.render.fps_base=1;scene.frame_start=shot.get('first',1);scene.frame_end=scene.frame_start+shot['frames']-1
scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB';scene.render.filepath='//frames/f-';scene.frame_set(scene.frame_start)
bpy.ops.wm.save_as_mainfile(filepath=str(dest/'scene.blend'));bpy.ops.render.render(animation=True)
