import rhinoscriptsyntax as rs
import Rhino
import System.Drawing


def create_layers():
    structure = [
        ("00_CTRL", (128, 128, 128), False, [
            ("CTRL_Grid", (100, 150, 255), False, 0.0),
            ("CTRL_Level", (180, 220, 255), False, 0.0),
            ("CTRL_Boundary", (255, 80, 80), False, 0.0),
        ]),
        ("01_SITE", (128, 128, 128), False, [
            ("SITE_Terrain", (150, 120, 90), False, 0.0),
            ("SITE_Road_Paving", (80, 80, 80), False, 0.0),
            ("SITE_Furniture", (180, 140, 100), False, 0.0),
        ]),
        ("02_BUILDING", (128, 128, 128), False, [
            ("BLDG_Structure", (120, 120, 120), False, 0.0),
            ("BLDG_Wall_Ext", (200, 200, 200), False, 0.0),
            ("BLDG_Glass_Ext", (150, 220, 220), False, 0.0),
            ("BLDG_Stair_Ramp", (160, 160, 160), False, 0.0),
            ("BLDG_Roof", (90, 100, 110), False, 0.0),
        ]),
        ("03_INTERIOR", (128, 128, 128), False, [
            ("INT_Wall", (240, 190, 130), False, 0.0),
            ("INT_Floor", (230, 210, 190), False, 0.0),
            ("INT_Ceiling", (245, 245, 240), False, 0.0),
            ("INT_Furniture", (75, 160, 120), False, 0.0),
            ("INT_Lighting", (255, 220, 100), False, 0.0),
            ("INT_Detail", (140, 110, 140), False, 0.0),
        ]),
        ("04_INTERACTIVE", (128, 128, 128), False, [
            ("IT_Hardware", (0, 120, 255), False, 0.0),
            ("IT_Display", (180, 50, 255), False, 0.0),
            ("IT_Conduit", (200, 100, 0), False, 0.0),
            ("IT_Cone", (50, 255, 150), False, 0.7),
            ("IT_Trigger_Area", (255, 128, 0), False, 0.0),
        ]),
        ("05_RENDER", (128, 128, 128), False, [
            ("RND_Lighting", (255, 180, 0), False, 0.0),
            ("RND_Camera", (150, 0, 0), False, 0.0),
            ("RND_Entourage", (120, 200, 120), False, 0.0),
            ("RND_Props", (210, 180, 150), False, 0.0),
        ]),
        ("90_REFERENCE", (128, 128, 128), True, [
            ("REF_CAD_2D", (150, 150, 150), False, 0.0),
            ("REF_Client_Model", (140, 150, 100), False, 0.0),
            ("REF_Consultant", (110, 130, 150), False, 0.0),
        ]),
        ("99_TEMP", (128, 128, 128), False, [
            ("TEMP_Incoming", (255, 0, 0), False, 0.0),
            ("TEMP_Archive", (150, 50, 50), False, 0.0),
        ])
    ]

    print("Starting layer generation...")
    rs.EnableRedraw(False)

    try:
        doc = Rhino.RhinoDoc.ActiveDoc

        for parent_name, parent_rgb, parent_locked, sublayers in structure:
            parent_color = System.Drawing.Color.FromArgb(*parent_rgb)
            rs.AddLayer(parent_name, parent_color, locked=parent_locked)

            for sublayer_name, sublayer_rgb, sublayer_locked, transparency in sublayers:
                sublayer_color = System.Drawing.Color.FromArgb(*sublayer_rgb)
                full_sublayer_name = "{}::{}".format(parent_name, sublayer_name)
                sublayer_id = rs.AddLayer(full_sublayer_name, sublayer_color, locked=sublayer_locked)

                if transparency > 0.0:
                    layer = doc.Layers.FindId(sublayer_id)
                    if layer:
                        layer.Transparency = transparency
                        layer.CommitChanges()

        print("Layer generation complete.")
    except Exception as error:
        print("Layer generation failed: {}".format(error))
    finally:
        rs.EnableRedraw(True)


if __name__ == "__main__":
    create_layers()
