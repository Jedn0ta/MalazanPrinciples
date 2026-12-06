"""Install as a Blender add-on. In the 3D View, use N > Darujhistan."""
import bpy

bl_info = {
    "name": "Darujhistan Map Editor",
    "author": "Malaz",
    "version": (1, 1, 0),
    "blender": (4, 3, 0),
    "location": "3D View > Sidebar > Darujhistan",
    "category": "Object",
}

CATALOG = "Díly | samostatně vybratelné"
ADDITIONS = "Vlastní umístění · NÁVRH"


def catalog():
    return bpy.data.collections.get(CATALOG)


def editable(obj):
    return (
        obj is not None and obj.type == "MESH" and obj.library is None
        and bool(obj.get("module_id")) and not obj.asset_data
        and not obj.get("source_status") and len(obj.users_scene) == 1
    )


def editor_ready(context):
    return (
        context.scene is not None and context.scene.name.startswith("Darujhistan |")
        and catalog() is not None and catalog() not in context.scene.collection.children.values()
        and context.mode == "OBJECT"
    )


def source_module(context):
    group = catalog()
    obj = group.objects.get(context.scene.daru_editor_module) if group else None
    if obj and obj.type == "MESH" and obj.get("module_id"):
        return obj
    return None



def set_module_metadata(obj, template):
    obj["module_id"] = template["module_id"]
    obj["status"] = "NÁVRH"
    for key in ("wall_grips", "roof_crossing", "street_detail"):
        if key in template:
            obj[key] = template[key]
        elif key in obj:
            del obj[key]


def already_in_catalog(obj):
    ident = obj.get("module_id")
    return ident and any(item.get("module_id") == ident for item in catalog().objects)


def additions(scene):
    group = next((child for child in scene.collection.children if child.get("daru_editor_additions")), None)
    if group is None:
        group = bpy.data.collections.new(ADDITIONS)
        group["daru_editor_additions"] = True
        scene.collection.children.link(group)
    return group


class DARU_OT_add_module(bpy.types.Operator):
    bl_idname = "daru.add_module"
    bl_label = "Přidat u 3D kurzoru"
    bl_description = "Vloží nový objekt do aktuální scény"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return editor_ready(context) and source_module(context) is not None

    def execute(self, context):
        template = source_module(context)
        obj = bpy.data.objects.new(template.name, template.data)
        additions(context.scene).objects.link(obj)
        obj.location = context.scene.cursor.location
        set_module_metadata(obj, template)
        for other in context.selected_objects:
            other.select_set(False)
        obj.select_set(True)
        context.view_layer.objects.active = obj
        return {"FINISHED"}


class DARU_OT_replace_module(bpy.types.Operator):
    bl_idname = "daru.replace_module"
    bl_label = "Vyměnit vybraný objekt"
    bl_description = "Vymění geometrii aktivního objektu a zachová jeho transformaci"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return editor_ready(context) and editable(context.active_object) and source_module(context) is not None

    def execute(self, context):
        obj = context.active_object
        template = source_module(context)
        obj.data = template.data
        set_module_metadata(obj, template)
        return {"FINISHED"}


class DARU_OT_unique_mesh(bpy.types.Operator):
    bl_idname = "daru.unique_mesh"
    bl_label = "Osamostatnit geometrii"
    bl_description = "Připraví aktivní objekt na úpravu sítě bez vlivu na další kopie"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return (
            editor_ready(context) and editable(context.active_object)
            and context.active_object.data.users > 1
        )

    def execute(self, context):
        obj = context.active_object
        obj.data = obj.data.copy()
        return {"FINISHED"}


class DARU_OT_remove_objects(bpy.types.Operator):
    bl_idname = "daru.remove_objects"
    bl_label = "Odebrat vybrané objekty"
    bl_description = "Odebere vybrané herní objekty v této scéně"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        return editor_ready(context) and any(editable(obj) for obj in context.selected_objects)

    def invoke(self, context, event):
        return context.window_manager.invoke_confirm(self, event)

    def execute(self, context):
        selected = [obj for obj in context.selected_objects if editable(obj)]
        for obj in selected:
            bpy.data.objects.remove(obj, do_unlink=True)
        self.report({"INFO"}, f"Odebrané objekty: {len(selected)}")
        return {"FINISHED"}


class DARU_OT_register_module(bpy.types.Operator):
    bl_idname = "daru.register_module"
    bl_label = "Zkopírovat výběr do katalogu"
    bl_description = "Přidá vlastní importovanou síť do katalogu modulů"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        return (
            editor_ready(context) and obj is not None and obj.type == "MESH"
            and obj.library is None and not obj.asset_data and not already_in_catalog(obj)
            and not obj.get("source_status") and len(obj.users_scene) == 1
            and any(group.name.partition(" · ")[0] not in {"01", "02", "03", "07"}
                    for group in obj.users_collection)
        )

    def execute(self, context):
        obj = context.active_object
        template = bpy.data.objects.new(f"Vlastní · {obj.name}", obj.data.copy())
        catalog().objects.link(template)
        template.asset_mark()
        template["module_id"] = obj.get("module_id", template.name)
        template["status"] = "NÁVRH"
        for key in ("wall_grips", "roof_crossing", "street_detail"):
            if key in obj:
                template[key] = obj[key]
        set_module_metadata(obj, template)
        context.scene.daru_editor_module = template.name
        return {"FINISHED"}


class DARU_PT_map_editor(bpy.types.Panel):
    bl_label = "Stavba města"
    bl_idname = "DARU_PT_map_editor"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Darujhistan"

    @classmethod
    def poll(cls, context):
        return context.scene is not None and context.scene.name.startswith("Darujhistan |")

    def draw(self, context):
        layout = self.layout
        if not editor_ready(context):
            layout.label(text="Použij scénu města nebo bazaru v Object Mode.")
            return
        layout.prop_search(context.scene, "daru_editor_module", catalog(), "objects", text="Modul")
        layout.operator("daru.add_module", icon="ADD")
        layout.operator("daru.replace_module", icon="FILE_REFRESH")
        layout.operator("daru.unique_mesh", icon="MESH_DATA")
        layout.operator("daru.remove_objects", icon="TRASH")
        layout.separator()
        layout.operator("daru.register_module", icon="ASSET_MANAGER")
        export = layout.operator("export_scene.gltf", text="Exportovat aktivní scénu do GLB", icon="EXPORT")
        export.export_format = "GLB"
        export.use_active_scene = True
        export.export_extras = True


CLASSES = (
    DARU_OT_add_module, DARU_OT_replace_module, DARU_OT_unique_mesh,
    DARU_OT_remove_objects, DARU_OT_register_module, DARU_PT_map_editor
)


def register():
    for cls in CLASSES:
        bpy.utils.register_class(cls)
    bpy.types.Scene.daru_editor_module = bpy.props.StringProperty(name="Modul Darujhistanu")


def unregister():
    del bpy.types.Scene.daru_editor_module
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
